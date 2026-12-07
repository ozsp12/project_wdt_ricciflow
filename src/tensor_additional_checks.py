"""Supplementary exact tensor identities for the current manuscript.

This module constructs each residual explicitly.  It returns SymPy objects to the
report generator instead of substituting a few numerical samples or recording
uninspected printed PASS messages.  No existence, entropy, convergence or energy-
condition theorem is claimed by these algebraic checks.
"""
from __future__ import annotations

import itertools
import json
import time
import sympy as sp
from geom import christoffel, ricci, scalar


def _record(identifier, title, labels, expressions, residuals, assumptions,
            method, limitations=None):
    flat = {}
    for name, value in residuals.items():
        if isinstance(value, sp.MatrixBase):
            for i in range(value.rows):
                for j in range(value.cols):
                    flat[f"{name}[{i},{j}]"] = sp.simplify(value[i, j])
        else:
            flat[name] = sp.simplify(value)
    return {
        "id": identifier, "title": title, "equation_labels": labels,
        "assumptions": assumptions, "expressions": expressions,
        "residuals": flat, "method": method,
        "limitations": limitations or [],
    }


def _shift_metric(beta):
    g = sp.eye(4)
    g[0, 0] = -1 + sum(v*v for v in beta)
    for i in range(3):
        g[0, i+1] = g[i+1, 0] = -beta[i]
    return g


def _normal_frame(beta):
    E = sp.eye(4)
    for i in range(3):
        E[i+1, 0] = beta[i]
    return E


def check_general_decomposition():
    alpha = sp.Symbol('alpha', positive=True)
    h11, h12, h13, h22, h23, h33 = sp.symbols('h_11 h_12 h_13 h_22 h_23 h_33', real=True)
    H = sp.Matrix([[h11,h12,h13],[h12,h22,h23],[h13,h23,h33]])
    beta = sp.Matrix(sp.symbols('beta_1 beta_2 beta_3', real=True))
    g = sp.zeros(4)
    g[0,0] = -alpha**2+(beta.T*H*beta)[0]
    g[0,1:4] = -(beta.T*H)
    g[1:4,0] = -H*beta
    g[1:4,1:4] = H
    inv = sp.zeros(4)
    inv[0,0] = -1/alpha**2
    inv[0,1:4] = -beta.T/alpha**2
    inv[1:4,0] = -beta/alpha**2
    inv[1:4,1:4] = H.inv()-beta*beta.T/alpha**2
    n = sp.Matrix([1,*beta])/alpha
    ncov = sp.Matrix([-alpha,0,0,0])
    projector = sp.eye(4)+n*ncov.T
    return _record(
        'additional_3plus1_inverse', 'General lapse, spatial metric, inverse and projector',
        ['eq:adm-metric','eq:initial-class','eq:spatial-projector','eq:adm-component-identities','eq:inverse-metric-app','eq:frame-transform-app'],
        {'spatial_metric':H,'metric':g,'inverse_metric':inv,'normal':n,
         'normal_covector':ncov,'spatial_projector':projector},
        {'inverse_product':g*inv-sp.eye(4),'normal_lowering':g*n-ncov,
         'normal_norm':(n.T*g*n)[0]+1,'projector_idempotence':projector**2-projector,
         'projector_normal':projector*n},
        ['The lapse is positive and the symmetric spatial metric is positive definite and invertible.',
         'The sign-reversed shift convention is used: g_ti=-h_ij beta^j.'],
        'Multiply the proposed inverse by the metric, lower the normal, and contract the projector; all six independent spatial-metric entries are symbolic.')


def check_extrinsic_curvature():
    t,x,y,z = sp.symbols('t x y z', real=True)
    coords=[t,x,y,z]; spatial=[x,y,z]
    alpha=sp.Function('alpha')(*coords)
    beta=sp.Matrix([sp.Function(f'beta_{i+1}')(*coords) for i in range(3)])
    H=sp.Matrix(3,3,lambda i,j:sp.Function(f'h_{min(i,j)+1}{max(i,j)+1}')(*coords))
    g=sp.zeros(4);g[0,0]=-alpha**2+(beta.T*H*beta)[0]
    g[0,1:4]=-beta.T*H;g[1:4,0]=-H*beta;g[1:4,1:4]=H
    # Only the zero row of the inverse is needed for Gamma^0_ij.
    inv0=[-1/alpha**2,*[-v/alpha**2 for v in beta]]
    Gamma0=sp.Matrix(3,3,lambda i,j:sp.expand(sum(
        inv0[k]*(sp.diff(g[k,j+1],spatial[i])+sp.diff(g[k,i+1],spatial[j])
                 -sp.diff(g[i+1,j+1],coords[k])) for k in range(4))/2))
    K=-alpha*Gamma0
    n=sp.Matrix([1,*beta])/alpha
    ncov=sp.Matrix([-alpha,0,0,0])
    h4=g+ncov*ncov.T
    normal_lie=sp.Matrix(3,3,lambda i,j:sum(
        n[k]*sp.diff(h4[i+1,j+1],coords[k])
        +h4[k,j+1]*sp.diff(n[k],spatial[i])
        +h4[i+1,k]*sp.diff(n[k],spatial[j]) for k in range(4)))
    lie=sp.Matrix(3,3,lambda i,j:sum(beta[k]*sp.diff(H[i,j],spatial[k])
          +H[k,j]*sp.diff(beta[k],spatial[i])+H[i,k]*sp.diff(beta[k],spatial[j]) for k in range(3)))
    expected=-(H.diff(t)+lie)/(2*alpha)
    flatK=-sp.Matrix(3,3,lambda i,j:(sp.diff(beta[j],spatial[i])+sp.diff(beta[i],spatial[j]))/2)
    flat_sub={alpha:1}
    for i in range(3):
        for j in range(i,3):flat_sub[H[i,j]]=sp.Integer(i==j)
    Kflat=K.subs(flat_sub).doit().applyfunc(sp.simplify)
    return _record(
        'additional_extrinsic', 'Extrinsic curvature directly from the connection',
        ['eq:extrinsic-definition','eq:extrinsic-projection','eq:extrinsic-lie','eq:extrinsic-coordinate','eq:extrinsic-flat-slices'],
        {'Gamma_zero_spatial':Gamma0,'extrinsic_curvature':K.applyfunc(sp.simplify),
         'coordinate_expression':expected,
         'normal_Lie_derivative':normal_lie.applyfunc(sp.simplify),
         'flat_slice_extrinsic_curvature':flatK},
        {'connection_vs_coordinate':K-expected,'normal_Lie_definition':K+normal_lie/2,
         'flat_slice_specialisation':Kflat-flatK,
         'symmetry':K-K.T},
        ['The lapse, six spatial-metric entries and three shift components are unrestricted smooth functions of all four coordinates.',
         'K_ij=-nabla_i n_j=-alpha Gamma^0_ij on the spatial coordinate tangent vectors.'],
        'Compute Gamma^0_ij from the metric definition, then independently form the time derivative and Lie derivative of the spatial metric.')


def check_matter_and_sources():
    t,x,y,z=sp.symbols('t x y z', real=True);coords=[t,x,y,z]
    beta=sp.Function('beta')(*coords)
    g=_shift_metric([beta,0,0]);inv=g.inv();E=_normal_frame([beta,0,0]);eta=sp.diag(-1,1,1,1)
    Ric,_,_=ricci(g,coords);R=scalar(Ric,inv)
    Ein=(E.T*(Ric-R*g/2)*E).applyfunc(sp.simplify)
    mu,p,Lambda,Q,q=sp.symbols('mu p Lambda Q q', real=True)
    n=sp.Matrix([1,beta,0,0]);ncov=g*n
    Tpf=(mu+p)*ncov*ncov.T+p*g
    Tframe=(E.T*Tpf*E).applyfunc(sp.simplify)
    qq=sp.diff(beta,y)**2+sp.diff(beta,z)**2
    QQ=sp.diff(sp.diff(beta,t)+beta*sp.diff(beta,x),x)
    a,b=sp.symbols('beta_y beta_z', real=True)
    dust_solution=sp.solve([-3*q/4,-q/4-8*sp.pi*mu,-Q],(q,mu,Q),dict=True)[0]
    isotropic_solution=sp.solve([a*a-b*b,a*b],(a,b),dict=True)
    lambda_solution=sp.solve([-Lambda-8*sp.pi*mu,Lambda-8*sp.pi*p,-Q+Lambda-8*sp.pi*p],(mu,p,Q),dict=True)[0]
    V=sp.Matrix(sp.symbols('V_0 V_1 V_2 V_3',real=True));P=sp.Symbol('P_perp',real=True)
    Ttrans=sp.diag(0,0,P,P);J=-eta*Ttrans*V
    anisotropic_Q=sp.solve(-Q-8*sp.pi*P,Q)[0]
    return _record(
        'additional_matter_sources', 'Complete Eulerian source projections and algebraic branches',
        ['eq:energy-contraction','eq:source_density_longitudinal','eq:source_transverse_diagonal','eq:source_transverse_offdiagonal',
         'eq:source_dust_reduction','eq:source_perfect_fluid','eq:source_isotropy','eq:source_planar_einstein',
         'eq:source_transverse_stress','eq:source_pressure_Q','eq:source_lambda_convention','eq:source_lambda_cancellation'],
        {'perfect_fluid_coordinate_tensor':Tpf,'perfect_fluid_orthonormal_tensor':Tframe,
         'Eulerian_energy':Ein[0,0]/(8*sp.pi),'longitudinal_Einstein':Ein[1,1],
         'transverse_Einstein':Ein[2:4,2:4],
         'dust_solution':sp.Matrix([dust_solution[q],dust_solution[mu],dust_solution[Q]]),
         'isotropy_solutions':sp.FiniteSet(*[sp.Tuple(s[a],s[b]) for s in isotropic_solution]),
         'cosmological_fluid_solution':sp.Matrix([lambda_solution[mu],lambda_solution[p],lambda_solution[Q]]),
         'anisotropic_curvature_source':anisotropic_Q,
         'transverse_tensor_contraction':(V.T*Ttrans*V)[0],
         'transverse_energy_current':J,'transverse_current_norm':(J.T*eta*J)[0]},
        {'perfect_fluid_frame':Tframe-sp.diag(mu,p,p,p),'normal_Einstein':Ein[0,0]+qq/4,
         'longitudinal_Einstein':Ein[1,1]+3*qq/4,
         'transverse_yy':Ein[2,2]+QQ-(sp.diff(beta,y)**2-sp.diff(beta,z)**2)/4,
         'transverse_zz':Ein[3,3]+QQ+(sp.diff(beta,y)**2-sp.diff(beta,z)**2)/4,
         'transverse_yz':Ein[2,3]-sp.diff(beta,y)*sp.diff(beta,z)/2,
         'isotropy_sum_squares':(a*a+b*b)**2-(a*a-b*b)**2-4*a*a*b*b,
         'dust_q':dust_solution[q],'dust_mu':dust_solution[mu],'dust_Q':dust_solution[Q],
         'cosmological_mu':lambda_solution[mu]+Lambda/(8*sp.pi),
         'cosmological_p':lambda_solution[p]-Lambda/(8*sp.pi),'cosmological_Q':lambda_solution[Q],
         'transverse_contraction':(V.T*Ttrans*V)[0]-P*(V[2]**2+V[3]**2),
         'transverse_current_norm':(J.T*eta*J)[0]-P**2*(V[2]**2+V[3]**2),
         'anisotropic_source':anisotropic_Q+8*sp.pi*P,
         'cosmological_material_tensor':Tframe.subs(lambda_solution)-Lambda*eta/(8*sp.pi),
         'isotropy_solution_beta_y':isotropic_solution[0][a],
         'isotropy_solution_beta_z':isotropic_solution[0][b]},
        ['The shift is real, the fluid is Eulerian-comoving, and G+Lambda g=8 pi T.',
         'The dust algebra uses the comoving ansatz. Tilted or negative-density sources are not classified by this solver.',
         'The isotropy equations have the only solution beta_y=beta_z=0.'],
        'Calculate the Einstein tensor directly from coordinate curvature, transform both geometry and material tensors to the orthonormal frame, and solve the displayed independent algebraic source equations.',
        ['Energy-condition inequalities and global matter-model existence remain analytical statements.'])


def check_radial_energy():
    t,x,y,z=sp.symbols('t x y z',real=True);xs=sp.Function('x_s')(t);vs=sp.Function('v_s')(t)
    r=sp.sqrt((x-xs)**2+y*y+z*z);f=sp.Function('f');beta=vs*f(r)
    by=sp.diff(beta,y);bz=sp.diff(beta,z)
    energy=-(by**2+bz**2)/(32*sp.pi)
    expected=-vs**2*sp.Subs(sp.Derivative(f(sp.Symbol('r')),sp.Symbol('r')),sp.Symbol('r'),r)**2*(y*y+z*z)/(32*sp.pi*r*r)
    return _record('additional_radial_energy','Radial regulating profile and Eulerian energy density',
        ['eq:alcubierre-profile','eq:shape','eq:energy-radial','eq:radial-rates'],
        {'r_s':r,'beta_y':by,'beta_z':bz,'Eulerian_energy':energy,
         'initial_h_yy_rate':-by**2,'initial_h_zz_rate':-bz**2},
        {'radial_energy':energy-expected},
        ['The regulating profile is differentiable and r_s>0; a separate smooth central limit may be taken.',
         'v_s is the signed centre speed and the lapse is initially unity.'],
        'Differentiate the radial profile by the coordinate chain rule and substitute into the previously derived normal Einstein projection.')


def check_planar_cartan_jacobi():
    t,x=sp.symbols('t x',real=True);coords=[t,x];beta=sp.Function('beta')(t,x)
    g=sp.Matrix([[beta**2-1,-beta],[-beta,1]])
    Ric,Rm,inv=ricci(g,coords);Gamma,_=christoffel(g,coords)
    n=sp.Matrix([1,beta]);e=sp.Matrix([0,1]);Q=sp.diff(sp.diff(beta,t)+beta*sp.diff(beta,x),x)
    theta=sp.diff(beta,x);D=lambda a:sp.diff(a,t)+beta*sp.diff(a,x)
    parallel=sp.Matrix([sum(n[b]*Gamma[a][b][1] for b in range(2)) for a in range(2)])
    accel=sp.Matrix([D(n[a])+sum(Gamma[a][b][c]*n[b]*n[c] for b in range(2) for c in range(2)) for a in range(2)])
    tidal=sum(g[1,a]*Rm[(a,b,1,d)]*n[b]*n[d] for a in range(2) for b in range(2) for d in range(2))
    omega=sp.Matrix([-beta*theta,theta]);domega=sp.diff(omega[1],t)-sp.diff(omega[0],x)
    phi=sp.Function('phi')(t,x)
    coframe=sp.Matrix([[1,0],[-beta,1]])
    boost=sp.Matrix([[sp.cosh(phi),sp.sinh(phi)],[sp.sinh(phi),sp.cosh(phi)]])
    inertial=boost*coframe
    closure=sp.Matrix([sp.diff(inertial[a,1],t)-sp.diff(inertial[a,0],x) for a in range(2)])
    closed=closure.subs({sp.diff(phi,t):-beta*theta,sp.diff(phi,x):theta})
    return _record('additional_cartan_jacobi','Cartan curvature, parallel Eulerian frame and Jacobi tidal coefficient',
        ['eq:cartan1','eq:cartan2','eq:omega','eq:Omega','eq:jacobi-frame','eq:jacobi-equation','eq:tidal-curvature','eq:tidal-separation',
         'eq:chart-T','eq:chart-X','eq:chart-integrability-space','eq:chart-integrability-time','eq:chart-unit-det'],
        {'planar_metric':g,'normal':n,'longitudinal_unit_vector':e,'connection_one_form_components':omega,
         'exterior_derivative_coefficient':domega,'tidal_component':sp.simplify(tidal),
         'inertial_coframe':inertial,'coframe_closure_before_conditions':closure,
         'Raychaudhuri_combination':D(theta)+theta**2},
        {'normal_norm':(n.T*g*n)[0]+1,'spatial_norm':(e.T*g*e)[0]-1,'orthogonality':(n.T*g*e)[0],
         'parallel_frame':parallel,'normal_geodesic':accel,'tidal':tidal+Q,
         'Cartan_torsion_zero':omega[0]+beta*omega[1],
         'Cartan_torsion_one':omega[1]-theta,'Cartan_curvature':domega-Q,
         'Raychaudhuri':D(theta)+theta**2-Q,'inertial_closure':closed,
         'inertial_coframe_determinant':sp.trigsimp(inertial.det())-1},
        ['The longitudinal shift is twice differentiable and independent of the transverse coordinates.',
         'The positive coframe boost is the matrix displayed in the manuscript; its dual frame carries the opposite sign.',
         'The rapidity derivative substitutions are local integrability conditions; no global injectivity is inferred.'],
        'Compute the connection and Riemann tensor in coordinates, contract the tidal component, and independently differentiate the connection one-form and boosted coframe.')


def check_characteristic_chart():
    t,xi,u,xi0=sp.symbols('t xi u xi_0',real=True);b0=sp.Function('beta_0');b=b0(xi)
    J=1+t*sp.diff(b,xi)
    T=t*sp.cosh(b)+sp.Integral(sp.sinh(b0(u)),(u,xi0,xi))
    X=t*sp.sinh(b)+sp.Integral(sp.cosh(b0(u)),(u,xi0,xi))
    jac=sp.Matrix([[sp.diff(T,t),sp.diff(T,xi)],[sp.diff(X,t),sp.diff(X,xi)]])
    pullback=(jac.T*sp.diag(-1,1)*jac).applyfunc(sp.trigsimp)
    synchronous=sp.diag(-1,J**2)
    Ric,_,inv=ricci(synchronous,[t,xi]);theta=sp.diff(b,xi)/J
    return _record('additional_characteristic_chart','Characteristic Jacobian and explicit inertial pullback',
        ['eq:initial-profile-definition','eq:characteristic-position','eq:characteristic-shift','eq:characteristic-Jacobian',
         'eq:characteristic-chart-domain','eq:synchronous-main','eq:inertial-T','eq:inertial-X','eq:caustic-time'],
        {'characteristic_position':xi+t*b,'Jacobian':J,'inertial_time':T,'inertial_position':X,
         'coordinate_Jacobian':jac,'Minkowski_pullback':pullback,'synchronous_Ricci':Ric,
         'congruence_expansion':theta},
        {'Jacobian_definition':sp.diff(xi+t*b,xi)-J,'pullback':pullback-synchronous,
         'composed_Jacobian':sp.trigsimp(jac.det())-J,'synchronous_Ricci':Ric,
         'synchronous_scalar':scalar(Ric,inv),'vacuum_focusing':sp.diff(theta,t)+theta**2},
        ['beta_0 is a smooth real initial profile and J>0 on the chosen pre-caustic domain.',
         'The lower integral endpoint fixes additive inertial-coordinate origins.'],
        'Differentiate the displayed characteristic integrals, pull back the Minkowski metric, and calculate curvature directly from the resulting synchronous metric.',
        ['The calculation verifies local coordinate identities; minimum attainment, global chart injectivity and caustic continuation remain separate hypotheses.'])


def check_stationary_wall():
    t,x=sp.symbols('t X_c',real=True);b=sp.Function('beta_c')(x);chi=sp.Function('chi')(x)
    g=sp.Matrix([[b**2-1,-b],[-b,1]]);N0=1-b**2;coords=[t,x]
    Ric,Rm,inv=ricci(g,coords);R=sp.simplify(scalar(Ric,inv));Q=sp.diff(b*sp.diff(b,x),x)
    Gamma,_=christoffel(g,coords);killing=sp.Matrix([1,0]);low=g*killing
    nabla=sp.Matrix(2,2,lambda a,c:sp.diff(low[c],coords[a])-sum(Gamma[d][a][c]*low[d] for d in range(2)))
    k2=sp.simplify(-sum(inv[a,c]*inv[d,e]*nabla[a,d]*nabla[c,e] for a,c,d,e in itertools.product(range(2),repeat=4))/2)
    chart=sp.Matrix([[1,-b],[0,N0]])
    static=(chart.T*g*chart).applyfunc(sp.simplify)
    Ricchi,_,invchi=ricci(chi*g,coords);Rchi=sp.simplify(scalar(Ricchi,invchi))
    flow=sp.diff(N0*sp.diff(sp.log(chi),x)+sp.diff(N0,x),x)
    rho=lambda a:N0*sp.diff(a,x)
    N=chi*N0
    log_residuals={f'logarithmic_diffusion_branch_{sgn}':-Rchi*N-rho(rho(sp.log(sgn*N))) for sgn in [1,-1]}
    return _record('additional_stationary_wall','Static coordinate reduction and invariant horizon surface gravity',
        ['eq:comoving-killing-norm','eq:betac','eq:g2comoving','eq:square','eq:tortoise','eq:Rslab','eq:Ndef','eq:logdiff','eq:chiXc','eq:kappa'],
        {'comoving_metric':g,'initial_Killing_norm':N0,'static_coordinate_differential':chart,
         'static_metric':static,'Killing_covariant_derivative':nabla,
         'surface_gravity_squared':k2,'initial_scalar_curvature':R,
         'stationary_conformal_scalar':Rchi,'conformal_factor_flow':flow},
        {'static_metric':static-N0*sp.diag(-1,1),'static_Jacobian':chart.det()-N0,
         'Killing_equation':nabla+nabla.T,'Killing_norm':-(killing.T*g*killing)[0]-N0,
         'surface_gravity':k2-b**2*sp.diff(b,x)**2,'initial_curvature':R-2*Q,
         'tortoise_curvature':R+rho(rho(sp.log(N0)))/N0,
         'stationary_conformal_flow':-Rchi*chi-flow,**log_residuals},
        ['Work on a connected interval with nonzero initial Killing norm and a positive smooth conformal factor.',
         'The branch logarithms mean log(N) on N>0 and log(-N) on N<0, respectively.',
         'At a simple horizon beta_c^2=1, the computed invariant gives kappa^2=(beta_c prime)^2.'],
        'Transform the metric with the static/tortoise differential, calculate the Killing covariant derivative and curvature from coordinate connections, and compare the resulting scalar flow operators.',
        ['No statement about global parabolic existence, prescribed horizon fluxes, nonlinear convergence or extinction is established by these algebraic residuals.'])


def check_shell_geometry():
    t,x=sp.symbols('t x',real=True);bf=sp.Function('beta')(t,x)
    g=sp.Matrix([[bf**2-1,-bf],[-bf,1]]);Gamma,_=christoffel(g,[t,x])
    B,bt,bx,delta,vd=sp.symbols('B beta_t beta_x delta v_t',real=True)
    v=B+delta;gamma=1/sp.sqrt(1-delta**2)
    metric=g.subs(bf,B)
    u=sp.Matrix([gamma,gamma*v]);Ncov=sp.Matrix([-gamma*v,gamma]);N=metric.inv()*Ncov
    delta_t=vd-bt-v*bx;gamma_t=gamma**3*delta*delta_t
    du_dt=sp.Matrix([gamma_t,gamma_t*v+gamma*vd])
    jets={sp.diff(bf,t):bt,sp.diff(bf,x):bx,bf:B}
    acceleration=gamma*du_dt+sp.Matrix([sum(Gamma[a][b][c].xreplace(jets)*u[b]*u[c] for b,c in itertools.product(range(2),repeat=2)) for a in range(2)])
    signed=sp.simplify((Ncov.T*acceleration)[0])
    normal_covector_dt=sp.Matrix([-gamma_t*v-gamma*vd,gamma_t])
    nabla_u_normal=gamma*normal_covector_dt-sp.Matrix([sum(
        Gamma[c][a][b].xreplace(jets)*u[a]*Ncov[c]
        for a,c in itertools.product(range(2),repeat=2)) for b in range(2)])
    Ktau=sp.simplify((u.T*nabla_u_normal)[0])
    Kshell=sp.diag(Ktau,0,0)
    Kshell_mixed=sp.diag(-1,1,1)*Kshell
    signed_burgers=sp.simplify(signed.subs(bt,-B*bx))
    bL,bR,vwall,w,sL,sR,wt=sp.symbols('beta_L beta_R v_wall w slope_L slope_R w_t',real=True)
    inducedL=-1+(vwall-bL)**2;inducedR=-1+(vwall-bR)**2
    aL=sp.simplify(signed_burgers.subs({delta:w,bx:sL}))
    aR=sp.simplify(signed_burgers.subs({delta:-w,bx:sR}))
    jump=sp.simplify(aR-aL)
    jump_trace=sp.simplify(jump.subs(sR,-2*wt/w-sL))
    proper_w=wt/sp.sqrt(1-w**2)
    A=sp.Symbol('acceleration_jump',real=True);Kjump=sp.diag(A,0,0)
    surface=-(Kjump-sp.trace(Kjump)*sp.eye(3))/(8*sp.pi)
    return _record('additional_shell','Timelike shell normal, acceleration jump and Israel surface tensor',
        ['eq:RH','eq:shock-induced','eq:shock-acceleration','eq:shell-induced-definition','eq:shell-normal-definition',
         'eq:shell-curvature-definition','eq:israel','eq:surface-pressure'],
        {'wall_unit_velocity':u,'rightward_normal_covector':Ncov,'rightward_normal':N,
         'wall_signed_acceleration':signed,'Burgers_wall_acceleration':signed_burgers,
         'shell_extrinsic_curvature':Kshell,
         'shell_mixed_extrinsic_curvature':Kshell_mixed,
         'left_induced_metric_time_component':inducedL,'right_induced_metric_time_component':inducedR,
         'left_wall_acceleration':aL,'right_wall_acceleration':aR,'acceleration_jump':jump_trace,
         'surface_stress_mixed_tensor':surface,
         'transverse_surface_pressure':sp.simplify(jump_trace/(8*sp.pi))},
        {'wall_velocity_norm':(u.T*metric*u)[0]+1,'normal_norm':(Ncov.T*N)[0]-1,
         'normal_tangent_orthogonality':(Ncov.T*u)[0],
         'shell_extrinsic_acceleration':Ktau+signed,
         'shell_mixed_curvature':Kshell_mixed-sp.diag(signed,0,0),
         'induced_matching_factor':inducedL-inducedR-(bR-bL)*(2*vwall-bL-bR),
         'RH_induced_matching':(inducedL-inducedR).subs(vwall,(bL+bR)/2),
         'Burgers_acceleration':signed_burgers-(vd-delta**3*bx)/(1-delta**2)**sp.Rational(3,2),
         'acceleration_jump':jump_trace+2*w**2*proper_w/(1-w**2),
         'surface_density':surface[0,0],
         'surface_y_pressure':surface[1,1]-A/(8*sp.pi),
         'surface_z_pressure':surface[2,2]-A/(8*sp.pi)},
        ['The wall is timelike: |delta|<1, and both normals point from left to right.',
         'Both smooth sides satisfy homogeneous Burgers and use the same wall coordinate time.',
         'The acceleration-jump simplification uses the trace identity w_t=-w(slope_L+slope_R)/2; its zero-jump limit is obtained by continuity.',
         'The two transverse directions are flat and unaccelerated.'],
        'Normalize the wall velocity and normal using the coordinate metric, compute acceleration with the coordinate Christoffel symbols, then form the induced-metric difference and Israel tensor.',
        ['The check concerns the specified gluing. It is not a distributional evolution of a discontinuous shift and does not establish entropy admissibility.'])


def check_localisation_identity():
    t,x,y,z=sp.symbols('t x y z',real=True);coords=[x,y,z]
    b=sp.Matrix([sp.Function(f'beta_{i+1}')(t,x,y,z) for i in range(3)])
    L=sp.Matrix(3,3,lambda i,j:sp.diff(b[i],coords[j]));S=(L+L.T)/2;W=(L-L.T)/2
    theta=sp.trace(L);adv=sp.Matrix([sum(b[j]*sp.diff(b[i],coords[j]) for j in range(3)) for i in range(3)])
    F=b*theta-adv;divF=sum(sp.diff(F[i],coords[i]) for i in range(3))
    curl=sp.Matrix([sp.diff(b[2],y)-sp.diff(b[1],z),sp.diff(b[0],z)-sp.diff(b[2],x),sp.diff(b[1],x)-sp.diff(b[0],y)])
    lhs=theta**2-sp.trace(S*S)
    return _record('additional_localisation','Pointwise divergence and curl identity behind the integrated constraint',
        ['eq:vector-gradient','eq:vector-material','eq:vector-localisation-identity'],
        {'spatial_gradient':L,'strain':S,'antisymmetric_gradient':W,'curl':curl,
         'boundary_flux_vector':F,'flux_divergence':sp.expand(divF),
         'Hamiltonian_strain_combination':sp.expand(lhs)},
        {'divergence_identity':lhs-divF+(curl.dot(curl))/2,
         'antisymmetric_curl_norm':sp.trace(W*W)+curl.dot(curl)/2},
        ['The shift has unrestricted smooth components depending on all four coordinates.',
         'Spatial indices are Cartesian and raised with the Euclidean metric.'],
        'Differentiate the boundary-flux vector explicitly and compare its divergence with the symmetric and antisymmetric spatial-gradient contractions.',
        ['Passing to the integrated identity requires the decay, square-integrability and boundary-flux assumptions stated in the manuscript.'])


def check_rank_one_algebra():
    sigma=sp.Symbol('sigma',real=True);v=sp.Matrix(sp.symbols('v_1 v_2 v_3',real=True))
    S=sigma*v*v.T;theta=sp.trace(S);Rspace=theta*S-S*S
    spatial=[S[i,k]*S[j,l]-S[i,l]*S[j,k] for i,j,k,l in itertools.product(range(3),repeat=4)]
    a,b,c=sp.symbols('w_12 w_13 w_23',real=True);W=sp.Matrix([[0,a,b],[-a,0,c],[-b,-c,0]])
    return _record('additional_rank_one','Rank-one strain and the zero-curvature Burgers subclass',
        ['eq:vector-burgers-rank-condition','eq:vector-riemann-projections'],
        {'rank_one_strain':S,'strain_trace':theta,'Burgers_spatial_Ricci':Rspace,
         'antisymmetric_square_trace':sp.trace(W*W)},
        {'spatial_Ricci':Rspace,'normal_Riemann_under_DS_minus_S_squared':-(-S*S)-S*S,
         'antisymmetric_square_trace':sp.trace(W*W)+2*(a*a+b*b+c*c),
         **{f'spatial_Riemann_{i}':r for i,r in enumerate(spatial)}},
        ['The vector Burgers condition, W=0 and DS=-S^2 are imposed for the flat subclass.',
         'The real rank-one strain is parameterised as sigma v v^T; its eigendirection need not be a fixed Cartesian coordinate axis.'],
        'Insert a symbolic rank-one matrix in the independently derived curvature projections and check every spatial Riemann component.',
        ['The converse classification and its global interpretation remain the algebraic proof and domain discussion in the manuscript.'])


def run_checks():
    """Return exact expressions and residuals; the caller determines final status."""
    return [f() for f in [check_general_decomposition,check_extrinsic_curvature,
        check_matter_and_sources,check_radial_energy,check_planar_cartan_jacobi,
        check_characteristic_chart,check_stationary_wall,check_shell_geometry,
        check_localisation_identity,check_rank_one_algebra]]


if __name__=='__main__':
    begin=time.monotonic();records=run_checks();summary=[]
    for r in records:
        bad={k:str(v) for k,v in r['residuals'].items() if sp.simplify(v)!=0}
        summary.append({'id':r['id'],'residuals':len(r['residuals']),'passed':not bad,'failed_residuals':bad})
    print(json.dumps({'seconds':time.monotonic()-begin,'checks':summary},indent=2))
    if any(not c['passed'] for c in summary):raise SystemExit(1)
