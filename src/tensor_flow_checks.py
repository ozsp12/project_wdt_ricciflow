"""Exact flow linearisation, conditional PDE algebra and vector benchmark.

These checks complement the independently computed coordinate curvatures.
They do not certify analytical existence, convergence or boundary conditions.
"""
from __future__ import annotations

import sympy as sp
from tensor_core import simplify


def canonical_evaluated_partials(expression):
    """Alpha-normalise dummy variables of an evaluated partial derivative.

    SymPy represents d_1 beta(t,X+b(t)) in two equivalent Subs forms after
    chain-rule differentiation. Both are converted to partial derivatives in
    independent argument slots before evaluation; no chain term is discarded.
    """
    def rewrite(value):
        derivative=value.expr;field=derivative.expr
        slots=sp.symbols(f'jet_0:{len(field.args)}')
        try:positions=[field.args.index(v) for v in derivative.variables]
        except ValueError:return value
        substitution=dict(zip(value.variables,value.point))
        points=tuple(a.xreplace(substitution) for a in field.args)
        partial=sp.Derivative(field.func(*slots),*[slots[i] for i in positions],evaluate=False)
        return sp.Subs(partial,slots,points)
    return expression.replace(lambda v:isinstance(v,sp.Subs)
               and isinstance(v.expr,sp.Derivative)
               and isinstance(v.expr.expr,sp.core.function.AppliedUndef),rewrite)


def run_checks():
    records = []
    t, x, y, z = sp.symbols('t x y z', real=True)
    X,u=sp.symbols('X u',real=True)
    beta=sp.Function('beta')(t,x);translation=sp.Function('b')(t);forcing=sp.Function('F')
    translated=beta.subs(x,X+translation)-sp.diff(translation,t)
    acceleration=sp.diff(beta,t)+beta*sp.diff(beta,x)
    translated_acceleration=sp.diff(translated,t)+translated*sp.diff(translated,X)
    g=sp.Matrix([[-1+beta**2,-beta],[-beta,1]])
    jac=sp.Matrix([[1,0],[sp.diff(translation,t),1]])
    transformed=jac.T*g.subs(x,X+translation)*jac
    expected=sp.Matrix([[-1+translated**2,-translated],[-translated,1]])
    integral=sp.Integral((t-u)*forcing(u),(u,0,t))
    vs=sp.Symbol('v_s',real=True);B=sp.Function('B');rigid=B(x-vs*t)
    rigid_Q=sp.diff(sp.diff(rigid,t)+rigid*sp.diff(rigid,x),x)
    rigid_expected=sp.diff(B(X),X)**2+(B(X)-vs)*sp.diff(B(X),X,2)
    records.append(dict(id='flow_translations_rigid',title='Forced translations and rigid-profile curvature',
        equation_labels=['eq:forced-burgers','eq:source_forced_burgers','eq:source_anisotropic_burgers',
                         'eq:translation-ode','eq:translation-integral','eq:translated-coordinates',
                         'eq:translated-shift','eq:translation-chain-rule','eq:remove-forcing-metric',
                         'eq:remove-forcing-equation','eq:rigid-planar'],
        assumptions=['The longitudinal profile and translation are smooth; connected spatial sections permit the stated integration function.',
                     'Homogeneous Burgers follows after imposing b second derivative equals F; the anisotropic branch also uses the separately checked pressure equation.',
                     'The rigid speed is constant; B is an arbitrary smooth one-dimensional profile.'],
        method='Apply the coordinate-map Jacobian to the metric, differentiate the transformed shift independently, and use the ordinary chain rule on a rigid translate.',
        expressions={r'\widetilde\beta':translated,r'\widetilde g_2':transformed,r'b(t)':integral,r'Q_{\mathrm{rigid}}':rigid_expected},
        residuals={'metric pullback':simplify(transformed-expected),
                   'translated acceleration':simplify(canonical_evaluated_partials(translated_acceleration-acceleration.subs(x,X+translation)+sp.diff(translation,t,2))),
                   'translation ODE':simplify(sp.diff(integral,t,2)-forcing(t)),
                   'translation initial position':simplify(integral.subs(t,0)),
                   'translation initial velocity':simplify(sp.diff(integral,t).subs(t,0)),
                   'forced spatial derivative':simplify(sp.diff(acceleration-forcing(t),x)-sp.diff(acceleration,x)),
                   'rigid chain rule':simplify(rigid_Q-rigid_expected.subs(X,x-vs*t))},
        limitations=['The local pullback does not prove global injectivity or continuation beyond a caustic. The source integration relies on the declared connected-domain hypotheses.']))
    coords = (t, x, y, z)
    eta = sp.diag(-1, 1, 1, 1)
    h = sp.Matrix(4, 4, lambda i,j: sp.Function(f'h_{min(i,j)}{max(i,j)}')(*coords))
    gamma = [[[sum(eta[a,d]*(sp.diff(h[d,c],coords[b])
                 +sp.diff(h[d,b],coords[c])-sp.diff(h[b,c],coords[d]))
                 for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
    ric = sp.Matrix(4,4,lambda b,c: sp.expand(sum(
        sp.diff(gamma[a][b][c],coords[a])-sp.diff(gamma[a][b][a],coords[c]) for a in range(4))))
    Z = sp.Matrix([sp.expand(sum(eta[b,c]*gamma[a][b][c]
                    for b in range(4) for c in range(4))) for a in range(4)])
    lie = sp.Matrix(4,4,lambda b,c:sum(eta[a,c]*sp.diff(Z[a],coords[b])
                    +eta[a,b]*sp.diff(Z[a],coords[c]) for a in range(4)))
    boxh = -h.diff(t,2)+h.diff(x,2)+h.diff(y,2)+h.diff(z,2)
    records.append(dict(id='flow_linearised_deturck',
        title='Independent Minkowski linearisation of Ricci--DeTurck flow',
        equation_labels=['eq:deturck-vector','eq:ricci-deturck','eq:flow-principal-part',
                         'eq:lorentzian-linear-flow'],
        assumptions=['The background is Minkowski in Cartesian coordinates, and the reference connection is zero.',
                     'The ten independent h_ab are unrestricted smooth functions; only terms linear in h are retained.'],
        method='Construct the linear Christoffel symbols directly, contract the linear Ricci tensor, form the DeTurck vector and its Lie derivative independently.',
        expressions={r'h_{ab}':h,r'Z^a':Z,r'R^{(1)}_{ab}':ric,r'(\mathcal L_Z\eta)_{ab}':lie,r'\Box h_{ab}':boxh},
        residuals={r'-2 R^{(1)}+\mathcal L_Z\eta-\Box h':simplify(-2*ric+lie-boxh)},
        limitations=['This verifies the principal linear operator, not nonlinear Lorentzian well-posedness.']))
    lam, omega, px, py, pz = sp.symbols('lambda omega p_x p_y p_z', real=True)
    mode=sp.exp(sp.I*(omega*t+px*x+py*y+pz*z)+(omega**2-px**2-py**2-pz**2)*lam)
    records.append(dict(id='flow_fourier',title='Fourier growth and the intrinsic flat spatial flow',
        equation_labels=['eq:lorentzian-fourier-growth','eq:spatial-flow-zero'],
        assumptions=['Physical time t and the independent flow parameter lambda are distinct.','The spatial metric is the constant Euclidean identity.'],
        method='Differentiate an exact Fourier mode in all four spacetime coordinates and in the auxiliary parameter. Constant spatial metric derivatives vanish identically.',
        expressions={r'k':mode,r'\partial_\lambda k':sp.diff(mode,lam),r'{}^{(3)}R_{ij}':sp.zeros(3)},
        residuals={'Fourier equation':simplify(sp.diff(mode,lam)+sp.diff(mode,t,2)-sum(sp.diff(mode,c,2) for c in (x,y,z))),
                   'constant spatial metric derivatives':sp.zeros(3)},
        limitations=['Fourier growth diagnoses the linear smoothing obstruction; it is not a general existence theorem.']))

    X = sp.Symbol('X',real=True);L=sp.Symbol('lambda',positive=True)
    M,N=sp.symbols('M N_infty',positive=True);D=1/N
    delta=M/sp.sqrt(4*sp.pi*D*L)*sp.exp(-X**2/(4*D*L))
    curvature=-sp.diff(delta,X,2)/N**2
    km,kp,Lh=sp.symbols('kappa_minus kappa_plus L_h',positive=True)
    mass=Lh-2*(km+kp)*L;endpoint=Lh/(2*(km+kp))
    q=sp.Function('R_seed')(L)
    chi=sp.exp(-sp.Integral(q,(L,0,L)))
    records.append(dict(id='flow_conditional_mass_asymptotic',
        title='Conditional flux balance and linearised decay coefficient',
        equation_labels=['eq:chiexp','eq:mass','eq:decay','eq:fluxes','eq:extinction'],
        assumptions=['The heat calculation is the linearisation about a positive constant Killing norm.',
                     'The interior mass balance assumes the prescribed fixed end fluxes +2 kappa_minus and -2 kappa_plus.',
                     'Conservation of the subluminal excess assumes vanishing end fluxes.'],
        method='Differentiate the Gaussian fundamental solution and integrate it exactly; compute its central linearised curvature. Integrate the separately prescribed constant mass-loss rate algebraically.',
        expressions={r'D':D,r'\delta':delta,r'R_{\mathrm{lin}}(\lambda,0)':simplify(curvature.subs(X,0)),
                     r'\int_{\mathbb R}\delta\,dX':sp.integrate(delta,(X,-sp.oo,sp.oo)),r'I(\lambda)':mass,r'\lambda_\star':endpoint,r'\chi':chi},
        residuals={'heat equation':simplify(sp.diff(delta,L)-D*sp.diff(delta,X,2)),
                   'Gaussian mass':simplify(sp.integrate(delta,(X,-sp.oo,sp.oo))-M),
                   'decay coefficient':simplify(curvature.subs(X,0)-M/(4*sp.sqrt(sp.pi*N))*L**(-sp.Rational(3,2))),
                   'specified flux balance':simplify(sp.diff(mass,L)+2*(km+kp)),
                   'mass exhaustion':simplify(mass.subs(L,endpoint)),
                   'conformal factor ODE':simplify(sp.diff(chi,L)+q*chi)},
        limitations=['This does not prove nonlinear convergence, supply horizon fluxes from an exterior solution, or establish smooth continuation through extinction.']))

    import verify_zhao_benchmark as b
    f,r,nu=b.f,b.r,b.nu;er,A,w,q=b.er,b.A,b.w,b.q
    transport=b.reduce_matrix(b.advection(w,q));stretch=b.reduce_matrix(b.advection(q,w));lap=b.reduce_matrix(b.laplacian(q))
    curl=b.reduce_matrix(b.curl(q));dot=b.a.dot(er)
    expectedcurl=(sp.diff(f,r)+f/r)*b.a+(f/r-sp.diff(f,r))*dot*er
    amp=nu*sp.diff(f,r,2)-b.b*sp.diff(f,r)-(b.b/r+4*nu/r**2)*f
    nonlinear=f**2/r*(dot*b.a-b.a.dot(b.a)*er)
    Rnn=-4*nu**2/r**4;Rrr=-Rnn;Rtan=b.b**2/r**2-4*nu**2/r**4
    gradient=b.reduce_matrix(b.gradient(w));S=(gradient+gradient.T)/2;theta=sp.trace(S)
    DS=b.reduce_matrix(sp.Matrix(3,3,lambda i,j:sum(w[k]*b.derivative(S[i,j],b.xyz[k]) for k in range(3))))
    Dtheta=sum(w[k]*b.derivative(theta,b.xyz[k]) for k in range(3))
    Rsp=b.reduce_matrix(DS+theta*S)
    residuals={
        'tangency':b.reduce_radial(q.dot(er)), 'divergence':b.reduce_radial(b.divergence(q)),
        'curl':b.reduce_matrix(curl-expectedcurl),'background transport':b.reduce_matrix(transport-b.W*sp.diff(f,r)*A),
        'stretching':b.reduce_matrix(stretch-b.W*q/r),
        'vector Laplacian':b.reduce_matrix(lap-(sp.diff(f,r,2)+2*sp.diff(f,r)/r-2*f/r**2)*A),
        'steady Burgers':b.reduce_matrix(b.advection(w,w)-nu*b.laplacian(w)),
        'linear generator':b.reduce_matrix(nu*lap-transport-stretch-amp*A),
        'quadratic term':b.reduce_matrix(b.advection(q,q)-nonlinear),
        'full perturbation expansion':b.reduce_matrix((w+b.eps*q).diff(b.t)+b.advection(w+b.eps*q,w+b.eps*q)-nu*b.laplacian(w+b.eps*q)-b.eps*(sp.diff(f,b.t)-amp)*A-b.eps**2*nonlinear),
        'Ricci shift projection':b.reduce_matrix(lap-b.scalar_gradient(b.divergence(q))-lap),
        'radial seed shift projection':b.reduce_matrix(b.laplacian(w)-b.scalar_gradient(b.divergence(w))),
        'Ricci normal':b.reduce_radial(-Dtheta-sp.trace(S*S)-Rnn),
        'Ricci spatial':b.reduce_matrix(Rsp-Rrr*(er*er.T)-Rtan*(sp.eye(3)-er*er.T)),
        'Ricci scalar':b.reduce_radial(-Rnn+sp.trace(Rsp)-2*b.b**2/r**2),
    }
    records.append(dict(id='flow_zhao_components',title='Nonradial vector Burgers: explicit Cartesian components',
        equation_labels=['eq:zhao-burgers','eq:zhao-seed','eq:zhao-steady-check','eq:zhao-perturbation',
                         'eq:zhao-div-curl','eq:zhao-two-convective','eq:zhao-vector-laplacian',
                         'eq:zhao-linear-amplitude','eq:zhao-simplified-amplitude','eq:zhao-ricci-projection','eq:zhao-seed-ricci','eq:zhao-quadratic'],
        assumptions=['The exterior region has r>r_0>0, positive viscosity nu and positive far-field speed b.',
                     'Cartesian differentiation uses the exact radial chain rule r^2=x^2+y^2+z^2.',
                     'The toroidal perturbation amplitude is an arbitrary smooth f(t,r).'],
        method='Differentiate Cartesian vector components before reducing by the radial polynomial constraint.',
        expressions={r'\mathbf w':w,r'\mathbf q':q,r'\nabla\times\mathbf q':curl,
                     r'(\mathbf w\cdot\nabla)\mathbf q':transport,r'(\mathbf q\cdot\nabla)\mathbf w':stretch,
                     r'\Delta\mathbf q':lap,r'\mathcal B_{\mathrm{lin}}':amp,r'R_{nn}':Rnn,r'R_{\hat r\hat r}':Rrr,r'R_{\hat\theta\hat\theta}':Rtan},
        residuals=residuals,
        limitations=['This is a flat-space operator check, not a proof of the cited nonlinear stability theorem.']))
    return records
