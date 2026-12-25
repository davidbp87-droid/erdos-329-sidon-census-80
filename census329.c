// Exact census of Sidon subsets of {1..n} for every n<=N (default 80),
// tallied by cardinality and by maximum element (cumulative over max gives each n).
// Backtracking in increasing order; a set is Sidon iff its positive differences
// are distinct. Difference set kept as two 64-bit masks (differences 1..127).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int N;
static unsigned long long bymax[128][32];
static int S[32];
static void rec(int start,int k,uint64_t d0,uint64_t d1){
  bymax[start-1][k]++; // max element = start-1 (0 for empty set)
  for(int x=start;x<=N;x++){
    uint64_t nd0=d0, nd1=d1; int ok=1;
    for(int i=0;i<k;i++){ int d=x-S[i];
      if(d<64){ if(d0>>d&1ULL){ok=0;break;} nd0|=1ULL<<d; }
      else { if(d1>>(d-64)&1ULL){ok=0;break;} nd1|=1ULL<<(d-64); } }
    if(!ok) continue;
    S[k]=x; rec(x+1,k+1,nd0,nd1);
  }
}
int main(int argc,char**argv){
  N = argc>1? atoi(argv[1]) : 80;
  if(N>127){fprintf(stderr,"N<=127\n");return 1;}
  rec(1,0,0,0);
  unsigned long long cum[32]={0};
  printf("n,total,max_size,counts_by_size_k0_k1_...\n");
  for(int n=0;n<=N;n++){
    for(int k=0;k<32;k++) cum[k]+=bymax[n][k];
    unsigned long long tot=0; int mx=0;
    for(int k=0;k<32;k++){ tot+=cum[k]; if(cum[k]) mx=k; }
    printf("%d,%llu,%d",n,tot,mx);
    for(int k=0;k<=mx;k++) printf(",%llu",cum[k]);
    printf("\n");
  }
  return 0;
}
