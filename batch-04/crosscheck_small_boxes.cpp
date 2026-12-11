#define PNS_VERIFY_NO_MAIN
#include "verify_candidate.cpp"

int main(){
    for(int mask=0;mask<16;++mask){vector<int>s;for(int i=0;i<4;++i)if(mask>>i&1)s.push_back(i);subsets[s.size()].push_back(s);}
    vector<V>cols;
    for(int code=0;code<81;++code){V v{};int c=code;for(int i=0;i<4;++i){v[i]=c%3-1;c/=3;}int first=0;for(int x:v)if(x){first=x;break;}if(first>=0)cols.push_back(v);}
    sort(cols.begin(),cols.end());assert(cols.size()==41);
    map<int,long long> checked_sources,checked_matrices;
    for(int c0=0;c0<41;++c0)for(int c1=c0;c1<41;++c1)for(int c2=c1;c2<41;++c2)for(int c3=c2;c3<41;++c3){
        Mat a{};int cs[4]={c0,c1,c2,c3};for(int i=0;i<4;++i)for(int j=0;j<4;++j)a[i][j]=cols[cs[j]][i];
        Basis B=basis(a);if(B.r!=2&&B.r!=3)continue;
        ++checked_matrices[B.r];int M=B.r==2?2:1;
        // Brute-force every source point.  Hence every attainable target
        // in these boxes is tested, independently of the interval solver.
        for(int x0=-M;x0<=M;++x0)for(int x1=-M;x1<=M;++x1)for(int x2=-M;x2<=M;++x2)for(int x3=-M;x3<=M;++x3){
            V x{x0,x1,x2,x3},y=multiply(a,x),z{};
            bool ok=bounded_solution(a,B,y,M,z);
            if(!ok){cerr<<"False negative rank="<<B.r<<"\n";printm(cerr,a);printv(cerr,x);return 1;}
            assert(norm(z)<=M&&multiply(a,z)==y);
            ++checked_sources[B.r];
        }
    }
    cout<<"PASS: every actual small-box image tested.\n";
    for(auto [r,n]:checked_sources)cout<<"rank "<<r<<": "<<checked_matrices[r]<<" matrices, "<<n<<" source points, M="<<(r==2?2:1)<<"\n";
}
