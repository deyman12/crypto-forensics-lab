/* fastc.c - the lab's deliberate step outside its pure-Python
 * premise: the Stage B hot path (PBKDF2 seed + BIP32 CKD +
 * pubkey) as one C call over OpenSSL, built with:
 *
 *   gcc -O3 -shared -fPIC -o fastc.so fastc.c -lcrypto
 *
 * The measured reason this exists as a compiled unit rather
 * than per-operation ctypes calls: crossing the Python/C
 * boundary per EC operation is slower than the lab's own
 * Jacobian arithmetic (1,376 vs 2,011 pubkeys/s, measured).
 * One call per survivor keeps the boundary crossings at
 * ~1 per derivation instead of ~10 per EC operation.
 *
 * Exports:
 *   int cfl_bip44_pubkey(const unsigned char *mnemonic,
 *                        int mnemonic_len,
 *                        unsigned char *out33);
 *     PBKDF2-HMAC-SHA512 (2048 rounds, salt "mnemonic") ->
 *     master key from "Bitcoin seed" -> CKD along
 *     m/44'/0'/0'/0/0 -> compressed pubkey (33 bytes).
 *     Returns 0 on success.
 *   int cfl_pubkey(const unsigned char *priv32,
 *                  unsigned char *out33);
 *     Compressed pubkey for a 32-byte private key.
 */
#include <string.h>
#include <stdlib.h>
#include <openssl/ec.h>
#include <openssl/evp.h>
#include <openssl/hmac.h>
#include <openssl/bn.h>
#include <openssl/obj_mac.h>

static const EC_GROUP *group(void) {
    static EC_GROUP *g = NULL;
    if (!g) g = EC_GROUP_new_by_curve_name(NID_secp256k1);
    return g;
}

static const BIGNUM *order(void) {
    static BIGNUM *n = NULL;
    if (!n) {
        n = BN_new();
        EC_GROUP_get_order(group(), n, NULL);
    }
    return n;
}

int cfl_pubkey(const unsigned char *priv32, unsigned char *out33) {
    BN_CTX *ctx = BN_CTX_new();
    BIGNUM *k = BN_bin2bn(priv32, 32, NULL);
    EC_POINT *p = EC_POINT_new(group());
    if (!EC_POINT_mul(group(), p, k, NULL, NULL, ctx)) return -1;
    size_t len = EC_POINT_point2oct(group(), p,
                                    POINT_CONVERSION_COMPRESSED,
                                    out33, 33, ctx);
    BN_free(k); EC_POINT_free(p); BN_CTX_free(ctx);
    return len == 33 ? 0 : -1;
}

/* one CKD step: updates k (BIGNUM) and c (32 bytes) in place */
static int ckd(BIGNUM *k, unsigned char *c, unsigned int index,
               BN_CTX *ctx) {
    unsigned char data[37];
    unsigned char out[64];
    unsigned int out_len = 0;
    if (index & 0x80000000u) {
        data[0] = 0;
        BN_bn2binpad(k, data + 1, 32);
    } else {
        EC_POINT *p = EC_POINT_new(group());
        unsigned char kb[32];
        BN_bn2binpad(k, kb, 32);
        if (!EC_POINT_mul(group(), p, k, NULL, NULL, ctx)) return -1;
        EC_POINT_point2oct(group(), p, POINT_CONVERSION_COMPRESSED,
                           data, 33, ctx);
        EC_POINT_free(p);
    }
    data[33] = (index >> 24) & 0xff;
    data[34] = (index >> 16) & 0xff;
    data[35] = (index >> 8) & 0xff;
    data[36] = index & 0xff;
    HMAC(EVP_sha512(), c, 32, data, 37, out, &out_len);
    BIGNUM *il = BN_bin2bn(out, 32, NULL);
    BN_mod_add(k, k, il, order(), ctx);
    memcpy(c, out + 32, 32);
    BN_free(il);
    return 0;
}

int cfl_bip44_pubkey(const unsigned char *mnemonic, int mnemonic_len,
                     unsigned char *out33) {
    unsigned char seed[64];
    unsigned char out[64];
    unsigned int out_len = 0;
    if (!PKCS5_PBKDF2_HMAC((const char *)mnemonic, mnemonic_len,
                           (const unsigned char *)"mnemonic", 8,
                           2048, EVP_sha512(), 64, seed))
        return -1;
    HMAC(EVP_sha512(), "Bitcoin seed", 12, seed, 64, out, &out_len);
    BN_CTX *ctx = BN_CTX_new();
    BIGNUM *k = BN_bin2bn(out, 32, NULL);
    unsigned char c[32];
    memcpy(c, out + 32, 32);
    const unsigned int path[5] = {
        44u | 0x80000000u, 0x80000000u, 0x80000000u, 0u, 0u};
    for (int i = 0; i < 5; i++) {
        if (ckd(k, c, path[i], ctx) != 0) return -1;
    }
    unsigned char kb[32];
    BN_bn2binpad(k, kb, 32);
    int rc = cfl_pubkey(kb, out33);
    BN_free(k); BN_CTX_free(ctx);
    return rc;
}

/* cfl_walk - a Kangaroo walk segment in C.
 * Starts at point (x, y), repeatedly adds jump points
 * (selected by x mod njumps, the lab's usual rule) until
 * the point is distinguished (x mod 2^dp_bits == 0) or
 * max_steps is exhausted. Jump points arrive as affine
 * coordinates (two 32-byte arrays per jump is wasteful;
 * they arrive as 64-byte x||y pairs). Returns steps taken;
 * the endpoint and accumulated distance go to the outs.
 */
int cfl_walk(const unsigned char *start33,
             const unsigned char *jump_pts, const long *jump_dists,
             int njumps, int dp_bits, long max_steps,
             unsigned char *out33, long *out_dist, long *out_steps) {
    BN_CTX *ctx = BN_CTX_new();
    EC_POINT *pt = EC_POINT_new(group());
    if (!EC_POINT_oct2point(group(), pt, start33, 33, ctx)) return -1;
    EC_POINT **jps = malloc(sizeof(EC_POINT *) * njumps);
    for (int i = 0; i < njumps; i++) {
        jps[i] = EC_POINT_new(group());
        EC_POINT_oct2point(group(), jps[i], jump_pts + i * 33, 33, ctx);
    }
    BIGNUM *x = BN_new();
    BIGNUM *y = BN_new();
    long dist = 0, steps = 0;
    unsigned long mask = dp_bits >= 31 ? 0x7ffffffful
                                        : ((1ul << dp_bits) - 1);
    while (steps < max_steps) {
        if (!EC_POINT_get_affine_coordinates(group(), pt, x, y, ctx))
            return -1;
        unsigned long xw = BN_mod_word(x, 1ul << 20);
        int idx = (int)(BN_mod_word(x, njumps));
        if (steps > 0 && (xw & mask) == 0) break;
        if (!EC_POINT_add(group(), pt, pt, jps[idx], ctx)) return -1;
        dist += jump_dists[idx];
        steps++;
        (void)xw;
    }
    EC_POINT_point2oct(group(), pt, POINT_CONVERSION_COMPRESSED,
                       out33, 33, ctx);
    *out_dist = dist;
    *out_steps = steps;
    for (int i = 0; i < njumps; i++) EC_POINT_free(jps[i]);
    free(jps);
    BN_free(x); BN_free(y); EC_POINT_free(pt); BN_CTX_free(ctx);
    return 0;
}
