#define PNS_NO_MAIN
#include "classify_affine.cpp"
#include <string>
using LL=long long;
LL floor_div(LL a,LL b){assert(b>0);LL q=a/b;if(a<0&&a%b)--q;return q;}
LL ceil_div(LL a,LL b){return -floor_div(-a,b);}
bool restrict_le(LL a,LL b,LL&lo,LL&hi){
    if(a>0)hi=min(hi,floor_div(b,a));
    else if(a<0)lo=max(lo,ceil_div(-b,-a));
    else if(b<0)return false;
    return lo<=hi;
}
LL closest_zero(LL lo,LL hi){assert(lo<=hi);return lo>0?lo:(hi<0?hi:0);}
V kernel_direction(const Mat&a,const Basis&B,int freecol){
    V v{};v[freecol]=B.D;
    for(int i=0;i<B.r;++i)for(int j=0;j<B.r;++j)v[B.J[i]]-=B.adj[i][j]*a[B.I[j]][freecol];
    assert(multiply(a,v)==V{});return v;
}
bool one_parameter_box(const V&c,const V&v,int M,V&z){
    // The actual free coordinate is r+D*k, 0<=r<D; its box bound
    // implies -M-1<=k<=M+1.  These are complete finite initial bounds.
    LL lo=-(LL)M-1,hi=(LL)M+1;
    for(int i=0;i<4;++i)for(int sg:{-1,1})if(!restrict_le(sg*v[i],M-sg*c[i],lo,hi))return false;
    LL k=closest_zero(lo,hi);for(int i=0;i<4;++i)z[i]=c[i]+v[i]*k;
    assert(norm(z)<=M);return true;
}
struct Inequality {LL a,b,c;};
struct Bound {LL base,slope;};
bool two_parameter_box(const V&c,const V&v,const V&w,int M,V&z){
    vector<Inequality> iq;LL L=1;
    for(int i=0;i<4;++i)for(int sg:{-1,1}){iq.push_back({sg*v[i],sg*w[i],M-sg*c[i]});if(w[i])L=lcm(L,(LL)abs(w[i]));}
    assert(L<=2);
    for(LL r=0;r<L;++r){
        // k1=L*q+r and |k1|<=M+1 imply |q|<=M+2.
        LL lo=-(LL)M-2,hi=(LL)M+2;bool good=true;
        vector<Bound> lower,upper;
        for(auto x:iq){
            LL rhs=x.c-x.a*r;
            if(x.b==0){if(!restrict_le(x.a*L,rhs,lo,hi)){good=false;break;}}
            else if(x.b>0)upper.push_back({floor_div(rhs,x.b),-x.a*L/x.b});
            else lower.push_back({ceil_div(-rhs,-x.b),-x.a*L/x.b});
        }
        if(!good)continue;
        for(auto l:lower)for(auto u:upper)if(!restrict_le(l.slope-u.slope,u.base-l.base,lo,hi))good=false;
        if(!good)continue;
        LL q=closest_zero(lo,hi), k1=L*q+r;
        LL klo=-(LL)M-1,khi=(LL)M+1;
        for(auto l:lower)klo=max(klo,l.base+l.slope*q);
        for(auto u:upper)khi=min(khi,u.base+u.slope*q);
        assert(klo<=khi);LL k2=closest_zero(klo,khi);
        for(int i=0;i<4;++i)z[i]=c[i]+v[i]*k1+w[i]*k2;
        assert(norm(z)<=M);return true;
    }
    return false;
}
bool bounded_solution(const Mat&a,const Basis&B,const V&y,int M,V&z){
    if(B.r==0){z=V{};return y==V{};}
    if(B.r==4){V free{};return solve_with_free(a,B,y,free,z)&&norm(z)<=M;}
    if(B.r==1){
        // Candidate targets are positive and <M, so |y_i|<=M.
        assert(norm(y)<=M);V free{};
        bool ok=solve_with_free(a,B,y,free,z);if(ok)assert(norm(z)<=M);return ok;
    }
    vector<V> kernel;for(int j:B.F)kernel.push_back(kernel_direction(a,B,j));
    int cases=1;for(size_t i=0;i<B.F.size();++i)cases*=B.D;
    for(int code=0;code<cases;++code){
        int ccode=code;V free{};for(int j:B.F){free[j]=ccode%B.D;ccode/=B.D;}
        V c{};if(!solve_with_free(a,B,y,free,c))continue;
        bool ok=B.r==3?one_parameter_box(c,kernel[0],M,z):two_parameter_box(c,kernel[0],kernel[1],M,z);
        if(ok){assert(multiply(a,z)==y);assert(norm(z)<=M);return true;}
    }
    return false;
}

#ifndef PNS_VERIFY_NO_MAIN
int main(int argc,char**argv){
    if(argc<4){cerr<<"usage: verify_candidate t u M [report.json]\n";return 2;}
    int t=stoi(argv[1]),u=stoi(argv[2]),M=stoi(argv[3]);assert(1<t&&t<u&&u<M);
    string report=argc>4?argv[4]:"tmp/continuation_pns/candidate_report.json";
    for(int mask=0;mask<16;++mask){vector<int>s;for(int i=0;i<4;++i)if(mask>>i&1)s.push_back(i);subsets[s.size()].push_back(s);}
    vector<V>cols,bs;
    for(int code=0;code<81;++code){V v{};int c=code;for(int i=0;i<4;++i){v[i]=c%3-1;c/=3;}bs.push_back(v);int first=0;for(int x:v)if(x){first=x;break;}if(first>=0)cols.push_back(v);}
    sort(cols.begin(),cols.end());assert(cols.size()==41);
    long long matrices=0,maps=0,antecedents=0;map<int,long long>rank_counts,antecedent_counts;
    int max_witness=0;Mat worstA{};V worstB{},worstZ{},worstW{};
    for(int c0=0;c0<41;++c0)for(int c1=c0;c1<41;++c1)for(int c2=c1;c2<41;++c2)for(int c3=c2;c3<41;++c3){
        Mat a{};int cs[4]={c0,c1,c2,c3};for(int i=0;i<4;++i)for(int j=0;j<4;++j)a[i][j]=cols[cs[j]][i];
        ++matrices;Basis B=basis(a);++rank_counts[B.r];
        for(const V&b:bs){
            ++maps;V y{},yy{},z{},w{};for(int i=0;i<4;++i){y[i]=t-b[i];yy[i]=u-b[i];}
            if(!bounded_solution(a,B,y,M,z))continue;
            ++antecedents;++antecedent_counts[B.r];
            if(!bounded_solution(a,B,yy,M,w)){
                ofstream o(report);o<<"{\"status\":\"FAIL\",\"t\":"<<t<<",\"u\":"<<u<<",\"M\":"<<M<<",\"rank\":"<<B.r<<",\"A\":";printm(o,a);o<<",\"b\":";printv(o,b);o<<",\"t_preimage\":";printv(o,z);o<<"}\n";
                cout<<"FAIL rank "<<B.r<<" after "<<maps<<" affine representatives\n";return 1;
            }
            if(norm(w)>max_witness){max_witness=norm(w);worstA=a;worstB=b;worstZ=z;worstW=w;}
        }
    }
    assert(matrices==135751);assert(maps==10995831);
    ofstream o(report);o<<"{\n\"status\":\"PASS\",\"good_tuple\":[1,"<<t<<','<<u<<','<<M<<"],\n\"canonical_matrices\":"<<matrices<<",\"affine_representatives\":"<<maps<<",\"true_antecedents\":"<<antecedents;
    auto printmap=[&](const string&key,const map<int,long long>&m){o<<",\n\""<<key<<"\":{";bool f=true;for(auto [k,v]:m){if(!f)o<<',';f=false;o<<'"'<<k<<"\":"<<v;}o<<'}';};
    printmap("matrix_rank_counts",rank_counts);printmap("true_antecedents_by_rank",antecedent_counts);
    o<<",\n\"max_returned_consequent_norm\":"<<max_witness<<",\"worst_A\":";printm(o,worstA);o<<",\"worst_b\":";printv(o,worstB);o<<",\"worst_t_preimage\":";printv(o,worstZ);o<<",\"worst_u_preimage\":";printv(o,worstW);o<<"\n}\n";
    cout<<"PASS "<<matrices<<" matrices, "<<maps<<" affine representatives, "<<antecedents<<" true antecedents. Max returned consequent norm "<<max_witness<<"\n";
    return 0;
}
#endif
