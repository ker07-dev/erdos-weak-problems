/* THE 1056 k=12 HUNT CENSUS (fast engine, C, exhaustive, Barrett 2^48).
 * S099. For every prime q in (LO, HI]: compute the prefix-factorial chain
 * f_j = j! mod q for j = 1..q-1, and M(q) := max over values v of
 * #{j in [1,q-1] : j! = v (mod q)}.
 *
 * Engine arithmetic: f, j < q <= HI <= 2^24, so f*j < 2^48. Barrett:
 * m = floor(2^48 / q) precomputed per prime; qhat = (x*m) >> 48 (__int128),
 * r = x - qhat*q, then conditional subtracts (r < 3q worst case). Residues
 * stay in PLAIN domain (no Montgomery transform): every reported value is
 * directly comparable with Python big-int arithmetic (dual-method law).
 *
 * Output: census1056k12_<lo>_<hi>.txt  "q M argmax" per prime;
 *          witnesses1056k12_<lo>_<hi>.txt CHAIN lines for M >= 12;
 *          stderr: progress + ALERT on M >= 13 (a k=12 witness candidate).
 *
 * Certification protocol: overlap segment [LO,HI] with the already
 * dual-verified baseline census1056.txt (primes <= 200000) and diff
 * line-by-line: byte-equal = engine certified against the old engine.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>

static unsigned char  *comp;   /* sieve, size HI+1 */
static unsigned short *cnt;    /* frequency, max q entries */

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s LO HI\n", argv[0]); return 1; }
    const long LO = atol(argv[1]);
    const long HI = atol(argv[2]);

    comp = (unsigned char *)calloc((size_t)HI + 2, 1);
    cnt  = (unsigned short *)calloc((size_t)HI + 2, sizeof(unsigned short));
    if (!comp || !cnt) { fprintf(stderr, "alloc failed\n"); return 1; }

    for (long i = 2; i * i <= HI; i++)
        if (!comp[i])
            for (long j = i * i; j <= HI; j += i) comp[j] = 1;

    char cpath[256], wpath[256];
    snprintf(cpath, sizeof cpath, "census1056k12_%ld_%ld.txt", LO, HI);
    snprintf(wpath, sizeof wpath, "witnesses1056k12_%ld_%ld.txt", LO, HI);
    FILE *out = fopen(cpath, "w");
    FILE *wf  = fopen(wpath, "w");
    if (!out || !wf) { fprintf(stderr, "open failed\n"); return 1; }

    long done = 0, npr = 0;
    for (long q = (LO < 3 ? 3 : LO); q <= HI; q++) {
        if (comp[q] || q % 2 == 0) { if (q == 2) { fprintf(out, "2 1 1\n"); } continue; }
        npr++;
        /* Barrett precompute: m = floor(2^48 / q) */
        unsigned __int128 two48 = (unsigned __int128)1 << 48;
        unsigned long long m = (unsigned long long)(two48 / (unsigned __int128)q);
        memset(cnt, 0, (size_t)q * sizeof(unsigned short));
        unsigned long long f = 1;              /* 1! = 1 */
        cnt[1]++;                              /* j = 1 */
        for (unsigned long long j = 2; j <= (unsigned long long)q - 1; j++) {
            unsigned __int128 x = (unsigned __int128)f * j;      /* < 2^48 */
            unsigned long long qh = (unsigned long long)((x * (unsigned __int128)m) >> 48);
            unsigned long long r = (unsigned long long)x - qh * (unsigned long long)q;
            while (r >= (unsigned long long)q) r -= (unsigned long long)q;
            f = r;
            cnt[f]++;
        }
        int M = 0; unsigned long long arg = 1;
        for (unsigned long long v = 1; v < (unsigned long long)q; v++)
            if (cnt[v] > M) { M = cnt[v]; arg = v; }
        fprintf(out, "%ld %d %llu\n", q, M, arg);
        if (M >= 12) {
            fprintf(wf, "CHAIN %ld value %llu M=%d:", q, arg, M);
            unsigned long long g = 1;
            for (unsigned long long j = 1; j <= (unsigned long long)q - 1; j++) {
                unsigned __int128 x = (unsigned __int128)g * (j == 1 ? 1 : j);
                unsigned long long qh = (unsigned long long)((x * (unsigned __int128)m) >> 48);
                unsigned long long r = (unsigned long long)x - qh * (unsigned long long)q;
                while (r >= (unsigned long long)q) r -= (unsigned long long)q;
                g = r;
                if (g == arg) fprintf(wf, " %llu", j);
            }
            fprintf(wf, "\n");
            fflush(wf);
        }
        if (M >= 13) {
            fprintf(stderr, "ALERT k=12 candidate prime %ld M=%d value=%llu\n", q, M, arg);
            fflush(stderr);
        }
        done++;
        if (done % 5000 == 0) {
            fprintf(stderr, "progress %ld/%ld at q=%ld\n", done, npr, q);
            fflush(stderr);
        }
    }
    fclose(out); fclose(wf);
    fprintf(stderr, "DONE %ld primes in (%ld,%ld]\n", npr, LO, HI);
    return 0;
}
