/* Batched rank mod p of [A_S | e] where A_S = selected columns of a table (rows x npts), e = first unit vector.
   ranks[b] = rank over F_p.  p < 2^31 so products fit in uint64. */
#include <stdint.h>
#include <string.h>
static uint64_t P;
static uint64_t pw(uint64_t a, uint64_t e){uint64_t r=1;a%=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
void rank_batch(uint64_t p, int rows, int npts, const uint32_t *tab, int k, const int32_t *idx, long B, int32_t *ranks){
  P = p; uint64_t M[64*40];
  for(long b=0;b<B;b++){
    int cols = k+1;
    for(int c=0;c<k;c++){ int x = idx[b*k+c]; for(int r=0;r<rows;r++) M[r*cols+c] = tab[(long)r*npts+x]; }
    for(int r=0;r<rows;r++) M[r*cols+k] = (r==0);
    int rank=0;
    for(int c=0;c<cols && rank<rows;c++){
      int piv=-1; for(int r=rank;r<rows;r++) if(M[r*cols+c]){piv=r;break;}
      if(piv<0) continue;
      if(piv!=rank) for(int j=0;j<cols;j++){uint64_t t=M[piv*cols+j];M[piv*cols+j]=M[rank*cols+j];M[rank*cols+j]=t;}
      uint64_t inv = pw(M[rank*cols+c], P-2);
      for(int j=c;j<cols;j++) M[rank*cols+j]=M[rank*cols+j]*inv%P;
      for(int r=0;r<rows;r++) if(r!=rank && M[r*cols+c]){ uint64_t f=M[r*cols+c];
        for(int j=c;j<cols;j++) M[r*cols+j]=(M[r*cols+j]+P-(f*M[rank*cols+j])%P)%P; }
      rank++;
    }
    ranks[b]=rank;
  }
}
