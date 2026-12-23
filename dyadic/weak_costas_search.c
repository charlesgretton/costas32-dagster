/* Search for permutations of order n satisfying the "residue-pair" relaxation of the Costas condition:
 * in every ordinary difference row (lag a = 1..n-1) of the permutation AND of its inverse, each residue
 * class mod n occurs at most twice. A Costas array satisfies it (a class holds two integers of the
 * admissible range, d and d-n, and each may occur once). For n a power of two this is equivalent to
 * the labelled dyadic caps at every level 2,4,...,n.
 *
 * Simulated annealing over transpositions, with incremental update of the violation count
 *   V = sum over orientations, lags and residues of max(0, count - 2).
 * usage: weak_costas_search N SEED RESTARTS STEPS_PER_RESTART
 * prints every solution found as: SOLUTION seed restart steps defect : p0 p1 ...
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 40
static int n, p[MAXN], q[MAXN];              /* q = inverse of p */
static int cnt[2][MAXN][MAXN];               /* cnt[orientation][lag][residue] */
static long V;
static unsigned long long s[2];
static inline unsigned long long rnd(void){  /* xorshift128+ */
  unsigned long long x=s[0],y=s[1]; s[0]=y; x^=x<<23; s[1]=x^y^(x>>17)^(y>>26); return s[1]+y; }
static inline double urand(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }

static inline void bump(int o,int a,int r,int d){
  int *c=&cnt[o][a][r];
  if(d>0){ if(*c>=2) V++; (*c)++; } else { (*c)--; if(*c>=2) V--; }
}
/* add (d=+1) or remove (d=-1) every pair that involves index i or j in array t (orientation o) */
static void touch(int o,const int *t,int i,int j,int d){
  for(int x=0;x<n;x++){
    if(x!=i){ int lo=x<i?x:i, hi=x<i?i:x; bump(o,hi-lo,((t[hi]-t[lo])%n+n)%n,d); }
    if(x!=j && x!=i){ int lo=x<j?x:j, hi=x<j?j:x; bump(o,hi-lo,((t[hi]-t[lo])%n+n)%n,d); }
  }
}
static void swap_cols(int i,int j){
  int u=p[i], v=p[j];
  touch(0,p,i,j,-1); touch(1,q,u,v,-1);
  p[i]=v; p[j]=u; q[u]=j; q[v]=i;
  touch(0,p,i,j,+1); touch(1,q,u,v,+1);
}
static int defect(void){
  static unsigned char seen[MAXN][2*MAXN]; memset(seen,0,sizeof seen); int e=0;
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ unsigned char *c=&seen[j-i][p[j]-p[i]+n]; if(*c) e++; *c=1; }
  return e;
}
int main(int argc,char**argv){
  if(argc<5){ fprintf(stderr,"usage: %s N SEED RESTARTS STEPS\n",argv[0]); return 1; }
  n=atoi(argv[1]); long seed=atol(argv[2]); int restarts=atoi(argv[3]); long steps=atol(argv[4]);
  if(n<4||n>=MAXN) return 1;
  s[0]=0x9E3779B97F4A7C15ULL^(unsigned long long)seed; s[1]=0xD1B54A32D192ED03ULL+(unsigned long long)seed*7919; for(int i=0;i<20;i++) rnd();
  int found=0; long bestV=1L<<60;
  for(int r=0;r<restarts;r++){
    for(int i=0;i<n;i++) p[i]=i;
    for(int i=n-1;i>0;i--){ int j=rnd()%(i+1); int t=p[i]; p[i]=p[j]; p[j]=t; }
    for(int i=0;i<n;i++) q[p[i]]=i;
    memset(cnt,0,sizeof cnt); V=0;
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ bump(0,j-i,((p[j]-p[i])%n+n)%n,1); bump(1,j-i,((q[j]-q[i])%n+n)%n,1); }
    double T0=1.0, T1=0.12; long st;
    for(st=0; st<steps && V>0; st++){
      double T=T0*pow(T1/T0,(double)st/steps);
      int i=rnd()%n, j=rnd()%n; if(i==j) continue;
      long before=V; swap_cols(i,j);
      if(V>before && urand()>=exp((before-V)/T)) swap_cols(i,j);
      if(V<bestV) bestV=V;
    }
    if(V==0){ found++; printf("SOLUTION seed=%ld restart=%d steps=%ld defect=%d :",seed,r,st,defect());
      for(int i=0;i<n;i++) printf(" %d",p[i]); printf("\n"); fflush(stdout); }
  }
  printf("DONE n=%d seed=%ld restarts=%d steps=%ld found=%d bestV=%ld\n",n,seed,restarts,steps,found,bestV);
  return 0;
}
