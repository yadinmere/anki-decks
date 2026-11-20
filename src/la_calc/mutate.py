import subprocess, sys
muts = {'la_cards.py': [("2**4*det(A)", "2*det(A)"), ("np.linalg.inv(B) @ np.linalg.inv(A)", "np.linalg.inv(A) @ np.linalg.inv(B)"),
                        ("== 5 - R(A)", "== 5 - R(A) + 1"), ("R(U) + R(W) - inter", "R(U) + R(W)"), ("np.prod(np.diag(A))", "np.sum(np.diag(A))"),
                        ("A@A + A@B + B@A + B@B", "A@A + 2*A@B + B@B"), ("np.trace(B @ A)", "np.trace(A) * np.trace(B)")],
        'calc_cards.py': [("- sp.Rational(1, 2)))", "- 1))"), ("+ sp.Rational(1, 6)))", "- sp.Rational(1, 6)))"), ("1/(1 + x**2)", "1/(1 - x**2)"),
                          ("(x - 1) - x, x, sp.oo) - 4", "(x - 1) - x, x, sp.oo) - 3"), ("-2*min(A)", "-2*max(A)"), ("+ 1/sp.sqrt(1 - x**2)", "- 1/sp.sqrt(1 - x**2)")]}
for f, ms in muts.items():
    orig = open(f).read()
    for a, b in ms:
        assert orig.count(a) >= 1, a
        open('mut_' + f, 'w').write(orig.replace(a, b, 1))
        out = subprocess.run([sys.executable, 'verify.py', 'mut_' + f[:-3]], capture_output=True, text=True).stdout
        print(f"{'CAUGHT' if 'CHECK FAILED' in out else 'MISSED'}  {f}: {a} -> {b}")
