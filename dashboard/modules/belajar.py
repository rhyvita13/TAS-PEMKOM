import numpy as np, sympy as sp, streamlit as st
from helpers import *


def learning_feedback():
    header("Learning Feedback", "Bab 7, 27", "Ketik turunan Anda; sistem memeriksa secara simbolik.")
    expr, _ = fun_input("f(x) =", "x**3*sin(x)", "lf_f")
    ans = st.text_input("Jawaban f'(x) Anda", "", key="lf_a")
    if expr is None or not ans:
        return
    try:
        a = parse_expr_safe(ans)
    except ValueError as exc:
        st.error(str(exc)); return
    true = sp.diff(expr, x)
    if sp.simplify(a - true) == 0:
        st.success("Benar.")
    else:
        st.warning("Belum tepat. Petunjuk: periksa aturan hasil kali/rantai.")
        if sp.simplify(a - expr.diff(x).subs(x, x)) != 0 and sp.simplify(a - expr) == 0:
            st.info("Itu f(x) sendiri, bukan turunannya.")


def quiz():
    header("Practice and Quiz", "Bab 27, 30")
    qs = [("Turunan x^2 adalah", ["2x", "x", "x^2"], 0), ("Integral 2x dx adalah", ["x^2 + C", "2", "x"], 0),
          ("lim sin(x)/x di 0 adalah", ["0", "1", "tidak ada"], 1)]
    score = 0
    for i, (q, o, c) in enumerate(qs):
        r = st.radio(q, o, index=None, key=f"qz{i}")
        if r is not None:
            ok = o.index(r) == c; score += ok
            (st.success if ok else st.error)("Benar" if ok else "Salah")
    st.metric("Skor", f"{score}/{len(qs)}")


def worked_examples():
    header("Worked Examples & Substitution Finder", "Bab 14.1", "Antiturunan dengan langkah verifikasi.")
    expr, _ = fun_input("Integran =", "2*x*cos(x**2)", "we_f")
    if expr is None:
        return
    try:
        F = sp.integrate(expr, x)
        st.latex(r"\int f\,dx = " + sp.latex(F) + " + C")
        st.write("Verifikasi turunan:", "benar" if sp.simplify(sp.diff(F, x) - expr) == 0 else "tidak cocok")
        st.write("Kandidat substitusi u:", [str(c) for c in sp.preorder_traversal(expr)
                                           if c.is_Pow or isinstance(c, sp.Function)][:5])
    except Exception as exc:
        st.error(f"Gagal: {exc}")
