#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using V = array<int,4>;
using Mat = array<V,4>;

int determinant(const Mat& a,int n) {
    if(n==0) return 1;
    if(n==1) return a[0][0];
    if(n==2) return a[0][0]*a[1][1]-a[0][1]*a[1][0];
    if(n==3) return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]);
    int ans=0;
    for(int j=0;j<n;++j) {
        Mat b{};
        for(int x=1;x<n;++x) for(int y=0,k=0;y<n;++y) if(y!=j) b[x-1][k++]=a[x][y];
        ans+=(j%2?-1:1)*a[0][j]*determinant(b,n-1);
    }
    return ans;
}
Mat adjugate(const Mat& a,int n) {
    Mat adj{};
    for(int i=0;i<n;++i) for(int j=0;j<n;++j) {
        Mat b{};
        for(int x=0,u=0;x<n;++x) if(x!=i) {
            for(int y=0,v=0;y<n;++y) if(y!=j) b[u][v++]=a[x][y];
            ++u;
        }
        adj[j][i]=((i+j)%2?-1:1)*determinant(b,n-1);
    }
    return adj;
}
int norm(const V& v) { int m=0;for(int x:v)m=max(m,abs(x));return m; }
V multiply(const Mat& a,const V& v) {
    V w{};for(int i=0;i<4;++i)for(int j=0;j<4;++j)w[i]+=a[i][j]*v[j];return w;
}
void printv(ostream& o,const V& v) {o<<'[';for(int i=0;i<4;++i)o<<(i?",":"")<<v[i];o<<']';}
void printm(ostream& o,const Mat& a) {o<<'[';for(int i=0;i<4;++i){if(i)o<<',';printv(o,a[i]);}o<<']';}

struct Basis {
    int r=0,D=1;
    vector<int> I,J,F;
    Mat adj{};
    V H{}; // A*H equals D*1 exactly when 1 is in the rational column space.
    bool ones=false;
};
vector<vector<int>> subsets[5];
Basis basis(const Mat& a) {
    Basis z;
    Mat B{};
    int signed_det=0;
    for(int r=4;r>=1;--r) {
        for(const auto& I:subsets[r]) for(const auto& J:subsets[r]) {
            Mat b{};for(int i=0;i<r;++i)for(int j=0;j<r;++j)b[i][j]=a[I[i]][J[j]];
            int d=determinant(b,r);
            if(abs(d)>abs(signed_det)) {signed_det=d;z.I=I;z.J=J;B=b;z.r=r;}
        }
        if(signed_det)break;
    }
    if(!z.r)return z;
    z.D=abs(signed_det);z.adj=adjugate(B,z.r);
    if(signed_det<0)for(auto& row:z.adj)for(int&x:row)x=-x;
    for(int j=0;j<4;++j)if(find(z.J.begin(),z.J.end(),j)==z.J.end())z.F.push_back(j);
    for(int i=0;i<z.r;++i)for(int j=0;j<z.r;++j)z.H[z.J[i]]+=z.adj[i][j];
    z.ones=multiply(a,z.H)==V{z.D,z.D,z.D,z.D};
    return z;
}
bool solve_with_free(const Mat& a,const Basis& B,const V& y,const V& free,V& z) {
    z=free;
    V rhs{};for(int i=0;i<B.r;++i){rhs[i]=y[B.I[i]];for(int j:B.F)rhs[i]-=a[B.I[i]][j]*free[j];}
    for(int i=0;i<B.r;++i){int s=0;for(int j=0;j<B.r;++j)s+=B.adj[i][j]*rhs[j];if(s%B.D)return false;z[B.J[i]]=s/B.D;}
    return multiply(a,z)==y;
}
bool solve_residues(const Mat& a,const Basis& B,const V& y,V& best) {
    bool found=false;V f{};int cases=1;for(size_t i=0;i<B.F.size();++i)cases*=B.D;
    for(int c=0;c<cases;++c){int cc=c;for(int j:B.F){f[j]=cc%B.D;cc/=B.D;}V z{};if(solve_with_free(a,B,y,f,z)&&(!found||norm(z)<norm(best))){found=true;best=z;}}
    return found;
}

struct Rep {Mat a{};V H{},b{},z{};int D=0,q=0,r=0;};
#ifndef PNS_NO_MAIN
int main(int argc,char**argv) {
    string path=argc>1?argv[1]:"tmp/continuation_pns/classification.json";
    for(int mask=0;mask<16;++mask){vector<int>s;for(int i=0;i<4;++i)if(mask>>i&1)s.push_back(i);subsets[s.size()].push_back(s);}
    vector<V> cols,bs;
    for(int code=0;code<81;++code){V v{};int c=code;for(int i=0;i<4;++i){v[i]=c%3-1;c/=3;}bs.push_back(v);int first=0;for(int x:v)if(x){first=x;break;}if(first>=0)cols.push_back(v);}
    sort(cols.begin(),cols.end());assert(cols.size()==41);
    map<int,long long> rank_count,det_count,q_count,full_q_count;
    map<int,Rep> reps,bad_values;
    map<pair<int,int>,Rep> slopes;
    long long count=0,ones_count=0;
    Rep maxH,maxInv; int maxHnum=0,maxHden=1,maxInvnum=0,maxInvden=1;
    for(int c0=0;c0<41;++c0)for(int c1=c0;c1<41;++c1)for(int c2=c1;c2<41;++c2)for(int c3=c2;c3<41;++c3){
        Mat a{};int cs[4]={c0,c1,c2,c3};for(int i=0;i<4;++i)for(int j=0;j<4;++j)a[i][j]=cols[cs[j]][i];
        ++count;Basis B=basis(a);++rank_count[B.r];
        if(B.r==4)++det_count[B.D];
        if(B.r==4) {
            int g=gcd(norm(B.H),B.D);
            pair<int,int> slope{norm(B.H)/g,B.D/g};
            if(!slopes.count(slope)){Rep R;R.a=a;R.H=B.H;R.D=B.D;R.r=4;slopes[slope]=R;}
        }
        if(B.ones){
            ++ones_count;int q=0;V eta{};
            if(B.r==4){int g=B.D;for(int h:B.H)g=gcd(g,abs(h));q=B.D/g;for(int i=0;i<4;++i)eta[i]=B.H[i]/g;}
            else {for(q=1;q<=B.D;++q)if(solve_residues(a,B,V{q,q,q,q},eta))break;assert(q<=B.D);}
            ++q_count[q];if(B.r==4)++full_q_count[q];
            if(!reps.count(q)||norm(eta)<norm(reps[q].H)){Rep R;R.a=a;R.H=eta;R.D=B.D;R.q=q;R.r=B.r;reps[q]=R;}
            int h=norm(B.H);
            if(h*maxHden>maxHnum*B.D){maxHnum=h;maxHden=B.D;maxH.a=a;maxH.H=B.H;maxH.D=B.D;maxH.r=B.r;}
            int inv=0;for(int i=0;i<B.r;++i){int s=0;for(int j=0;j<B.r;++j)s+=abs(B.adj[i][j]);inv=max(inv,s);}
            if(inv*maxInvden>maxInvnum*B.D){maxInvnum=inv;maxInvden=B.D;maxInv.a=a;maxInv.D=B.D;maxInv.r=B.r;}
        } else {
            if(B.r==0){Rep R;R.a=a;R.r=0;R.b=V{1,1,1,1};R.z=V{};if(!bad_values.count(1))bad_values[1]=R;continue;}
            V AH=multiply(a,B.H);int row=0;while(AH[row]==B.D)++row;int divisor=B.D-AH[row];
            for(const V& b:bs){
                V num{};for(int i=0;i<B.r;++i)for(int j=0;j<B.r;++j)num[B.J[i]]+=B.adj[i][j]*b[B.I[j]];
                V Anum=multiply(a,num);int rhs=B.D*b[row]-Anum[row];
                if(rhs%divisor)continue;
                int t=rhs/divisor;if(t<=0)continue;
                V y{};for(int i=0;i<4;++i)y[i]=t-b[i];V z{};
                if(solve_residues(a,B,y,z)&&(!bad_values.count(t)||norm(z)<norm(bad_values[t].z))){Rep R;R.a=a;R.r=B.r;R.b=b;R.z=z;bad_values[t]=R;}
            }
        }
    }
    assert(count==135751);
    ofstream o(path);o<<"{\n\"canonical_matrix_count\":"<<count<<",\n\"ones_in_column_space_count\":"<<ones_count;
    auto printmap=[&](const string&key,const map<int,long long>&m){o<<",\n\""<<key<<"\":{";bool f=true;for(auto [k,v]:m){if(!f)o<<',';f=false;o<<'"'<<k<<"\":"<<v;}o<<'}';};
    printmap("rank_counts",rank_count);printmap("full_rank_abs_determinants",det_count);printmap("direction_period_counts",q_count);printmap("full_rank_direction_period_counts",full_q_count);
    long long period=1;for(auto [q,v]:q_count)period=lcm(period,(long long)q);o<<",\n\"universal_direction_period\":"<<period;
    o<<",\n\"direction_representatives\":{";bool f=true;for(auto [q,R]:reps){if(!f)o<<',';f=false;o<<'"'<<q<<"\":{\"rank\":"<<R.r<<",\"minor_determinant_abs\":"<<R.D<<",\"A\":";printm(o,R.a);o<<",\"eta\":";printv(o,R.H);o<<",\"eta_inf_norm\":"<<norm(R.H)<<'}';}o<<'}';
    o<<",\n\"full_rank_direction_norm_representatives\":{";f=true;for(auto [s,R]:slopes){if(!f)o<<',';f=false;o<<'"'<<s.first<<'/'<<s.second<<"\":{\"A\":";printm(o,R.a);o<<",\"H\":";printv(o,R.H);o<<",\"D\":"<<R.D<<'}';}o<<'}';
    o<<",\n\"off_column_space_positive_t\":{";f=true;for(auto [t,R]:bad_values){if(!f)o<<',';f=false;o<<'"'<<t<<"\":{\"rank\":"<<R.r<<",\"A\":";printm(o,R.a);o<<",\"b\":";printv(o,R.b);o<<",\"z\":";printv(o,R.z);o<<'}';}o<<'}';
    o<<",\n\"chosen_basis_max_direction_norm\":{\"numerator\":"<<maxHnum<<",\"denominator\":"<<maxHden<<",\"rank\":"<<maxH.r<<",\"A\":";printm(o,maxH.a);o<<",\"H\":";printv(o,maxH.H);o<<'}';
    o<<",\n\"chosen_basis_max_inverse_row_l1\":{\"numerator\":"<<maxInvnum<<",\"denominator\":"<<maxInvden<<",\"rank\":"<<maxInv.r<<",\"A\":";printm(o,maxInv.a);o<<"}\n}\n";
    cout<<"Matrices "<<count<<"; column-space positive t max "<<bad_values.rbegin()->first<<"; universal period "<<period<<"\n";
    for(auto [q,R]:reps)cout<<"q="<<q<<" eta norm="<<norm(R.H)<<" rank="<<R.r<<"\n";
    cout<<"max chosen h norm "<<maxHnum<<'/'<<maxHden<<"; inverse row norm "<<maxInvnum<<'/'<<maxInvden<<"\n";
    return 0;
}
#endif
