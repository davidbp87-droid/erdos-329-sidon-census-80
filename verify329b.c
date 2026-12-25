// Independent second implementation: recursion over elements in decreasing
// order, Sidon test via pairwise SUMS bitmask (sums 2..2N in 3x64 bits).
// Counts Sidon subsets of {1..N} by cardinality. Usage: verify329b N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int N; static unsigned long long cnt[32]; static int S[32];
static void rec(int start,int k,uint64_t s0,uint64_t s1,uint64_t s2){
  cnt[k]++;
  for(int x=start;x>=1;x--){
    uint64_t n0=s0,n1=s1,n2=s2; int ok=1;
    for(int i=0;i<=k;i++){ int sm=x+(i<k?S[i]:x);
      if(sm<64){ if(s0>>sm&1ULL){ok=0;break;} n0|=1ULL<<sm; }
      else if(sm<128){ if(s1>>(sm-64)&1ULL){ok=0;break;} n1|=1ULL<<(sm-64); }
      else { if(s2>>(sm-128)&1ULL){ok=0;break;} n2|=1ULL<<(sm-128); } }
    if(!ok) continue;
    S[k]=x; rec(x-1,k+1,n0,n1,n2);
  }
}
int main(int argc,char**argv){
  N=atoi(argv[1]); if(N>95){fprintf(stderr,"N<=95\n");return 1;}
  rec(N,0,0,0,0);
  unsigned long long tot=0; int mx=0;
  for(int k=0;k<32;k++){tot+=cnt[k]; if(cnt[k])mx=k;}
  printf("%d,%llu,%d",N,tot,mx);
  for(int k=0;k<=mx;k++) printf(",%llu",cnt[k]);
  printf("\n"); return 0;
}
