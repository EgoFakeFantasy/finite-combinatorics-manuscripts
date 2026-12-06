// Independent exhaustive audit over F_5. C++17, no nonstandard libraries.
// Degree-2 sets: intersections of polynomial zero masks, not rank tables.
// Higher degree tests: direct row reduction over F_5, only for subsets of
// proper degree-2 closed sets. No geometry in generation or search.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using Mask=uint32_t;
constexpr int q=5, N=25;
constexpr Mask FULL=(1u<<N)-1;
int inv[5]={0,1,3,2,4};
int submul[5][5][5];
int pw(int a,int e){int r=1;while(e--)r=r*a%q;return r;}
using Row=array<int,25>;
array<vector<Row>,6> eval;
int nc[6];
int pop(Mask s){
 int count=0;
 while(s){ s &= s-1; ++count; }
 return count;
}
int idx(Mask s){
 assert(s!=0);
 int index=0;
 while((s&1u)==0){ s>>=1; ++index; }
 return index;
}
void init(){
 for(int a=0;a<5;a++)for(int b=0;b<5;b++)for(int c=0;c<5;c++)submul[a][b][c]=(a+25-b*c)%5;
 for(int d=1;d<=5;d++){
  vector<pair<int,int>> mons; for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i+j<=d)mons.push_back({i,j});
  nc[d]=mons.size();
  for(int x=0;x<5;x++)for(int y=0;y<5;y++){
   Row a{};int k=0;for(auto [i,j]:mons)a[k++]=pw(x,i)*pw(y,j)%5;eval[d].push_back(a);
  }
 }
}
unordered_set<Mask> closed_sets(int d){
 // Enumerate every nonzero polynomial, up to nonzero scalar multiple.
 int n=nc[d],total=1;for(int i=0;i<n;i++)total*=5;
 unordered_set<Mask> zeros;
 for(int r=1;r<total;r++){
  int z=r; Row c{}; for(int i=0;i<n;i++){c[i]=z%5;z/=5;}
  int i=0;while(c[i]==0)i++; if(c[i]!=1)continue;
  Mask s=0;for(int p=0;p<N;p++){int v=0;for(int i=0;i<n;i++)v+=c[i]*eval[d][p][i];if(v%5==0)s|=1u<<p;}
  zeros.insert(s);
 }
 vector<Mask> zz(zeros.begin(),zeros.end());sort(zz.begin(),zz.end(),[](Mask a,Mask b){return pop(a)<pop(b);});
 unordered_set<Mask> C{FULL};
 // Finite intersection closure, by induction over the zero masks.
 for(Mask z:zz){vector<Mask> old(C.begin(),C.end()); for(Mask s:old)C.insert(s&z);}
 cout<<"degree <= "<<d<<": "<<zeros.size()<<" zero masks, "<<C.size()<<" closed sets\n";
 return C;
}
bool closed(Mask S,int d){
 // A set is exactly the common zero set of equations of degree <= d
 // iff no omitted evaluation row is in the span of its included rows.
 int n=nc[d]; Row B[25]{};bool has[25]{};
 auto reduce=[&](Row& a){for(int i=0;i<n;i++)if(a[i]&&has[i]){int c=a[i]; for(int j=i;j<n;j++)a[j]=submul[a[j]][c][B[i][j]];}};
 for(Mask T=S;T;T&=T-1){Row a=eval[d][idx(T)];reduce(a);for(int i=0;i<n;i++)if(a[i]){int c=inv[a[i]];for(int j=i;j<n;j++)a[j]=a[j]*c%5;B[i]=a;has[i]=true;break;}}
 for(Mask T=FULL^S;T;T&=T-1){Row a=eval[d][idx(T)];reduce(a);bool nonzero=false;for(int j=0;j<n;j++)if(a[j]){nonzero=true;break;}if(!nonzero)return false;}
 return true;
}
int main(){
 init(); auto c1=closed_sets(1),c2=closed_sets(2); unordered_set<Mask> starts, candidates;
 for(Mask s:c2)if(!c1.count(s)){starts.insert(s);for(Mask t=s;;t=(t-1)&s){candidates.insert(t);if(!t)break;}}
 unordered_map<Mask,int> degree;long hist[7]{};
 for(Mask s:candidates){int d;if(c2.count(s))d=2;else{d=3;while(d<=5&&!closed(s,d))d++;}degree[s]=d;hist[d]++;}
 cout<<"degree-2 starts: "<<starts.size()<<"; distinct candidate subsets: "<<candidates.size()<<"\n";
 cout<<"candidate degree bins (<=2,3,4,5,>5): ";for(int i=2;i<=6;i++)cout<<hist[i]<<" ";cout<<"\n";
 vector<Mask> lines;
 // All affine lines: five vertical and twenty-five nonvertical.
 for(int a=0;a<5;a++){Mask s=0;for(int y=0;y<5;y++)s|=1u<<(5*a+y);lines.push_back(s);}
 for(int a=0;a<5;a++)for(int b=0;b<5;b++){Mask s=0;for(int x=0;x<5;x++)s|=1u<<(5*x+(a*x+b)%5);lines.push_back(s);}
 long long triples=0,quadruples=0,parallel=0,intersect=0;
 unordered_set<Mask> tails;
 for(Mask A:starts){for(Mask B=(A-1)&A;B;B=(B-1)&A){if(degree.at(B)!=3)continue;
  for(Mask C=(B-1)&B;C;C=(C-1)&B){if(degree.at(C)!=4)continue;
   triples++;tails.insert(C);int match=0;bool par=false;
   for(Mask l:lines)if((B&l)==l&&pop(C&l)==4)for(Mask m:lines)if(l!=m&&(l|m)==A&&pop(B&~l)==2){match++;par=!(l&m);}
   assert(match==1); if(par)parallel++;else intersect++;
  }
 }}
 for(Mask C:tails)for(Mask D=(C-1)&C;D;D=(D-1)&C)if(degree.at(D)==5)quadruples++;
 // Independently construct the predicted exact family, checking each degree.
 long long predicted=0;
 for(Mask l:lines)for(Mask m:lines)if(l!=m){Mask r=m&~l;for(Mask t=r;t;t=(t-1)&r)if(pop(t)==2){
  Mask A=l|m,B=l|t;assert(starts.count(A)&&degree.at(B)==3);
  for(Mask s=l;s;s=(s-1)&l)if(pop(s)==4)for(Mask u=t;;u=(u-1)&t){assert(degree.at(s|u)==4);predicted++;if(!u)break;}
 }}
 cout<<"all 3-term chains: "<<triples<<" (parallel "<<parallel<<", intersecting "<<intersect<<")\n";
 cout<<"distinct last sets: "<<tails.size()<<"; degree-5 proper subextensions: "<<quadruples<<"\n";
 cout<<"independent classified constructions: "<<predicted<<"\n";
 assert(triples==114000&&parallel==24000&&intersect==90000&&predicted==triples&&quadruples==0);
 cout<<"PASS: all F_5 chains match classification; no fourth term.\n";
}
