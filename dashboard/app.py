"""SMART CALCULUS WITH PYTHON. Jalankan: streamlit run dashboard/app.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streamlit as st
from modules import fungsi, simulator, numerik, aplikasi, visual, belajar

MENU = {
    "Beranda": [("Beranda", "Semua bab", None)],
    "Function Explorer": [
        ("Python Code", "Bab 1", fungsi.python_code),
        ("Function Explorer", "Bab 2, 3, 28", fungsi.function_explorer),
        ("Parameter Exploration", "Bab 3, 4, 11, 27", fungsi.parameter_exploration)],
    "Calculus Simulator": [
        ("Limit Explorer", "Bab 4", simulator.limit_explorer),
        ("Tangent Line Simulator", "Bab 6", simulator.tangent_simulator),
        ("Function Optimizer", "Bab 9", simulator.function_optimizer),
        ("Riemann Simulator", "Bab 12", simulator.riemann_simulator),
        ("FTC Explorer", "Bab 13", simulator.ftc_explorer),
        ("Area Between Curves", "Bab 15.1", simulator.area_between),
        ("Arc Length Lab", "Bab 15.3", simulator.arc_length),
        ("Sequence & Series Explorer", "Bab 18", simulator.series_explorer),
        ("Taylor Series Approximation", "Bab 19", simulator.taylor_page),
        ("Partial Derivative & Gradient", "Bab 21, 22", simulator.partial_gradient),
        ("Double Integral Lab", "Bab 23", simulator.double_integral),
        ("ODE Solver", "Bab 25", simulator.ode_solver)],
    "Numerical Laboratory": [
        ("Root Finder", "Bab 5, 10", numerik.root_finder),
        ("Galat Beda Hingga", "Bab 6", numerik.finite_difference),
        ("Integration Lab", "Bab 16", numerik.integration_lab),
        ("Euler vs RK4", "Bab 25", numerik.euler_vs_rk4)],
    "Real-Life Applications": [
        ("Motion Simulator", "Bab 8", aplikasi.motion_simulator),
        ("Gradient Descent Lab", "Bab 11, 22", aplikasi.gradient_descent_lab),
        ("Probability Lab", "Bab 17", aplikasi.probability_lab),
        ("Population, Logistic & SIR", "Bab 25", aplikasi.population_sir),
        ("Projectile", "Bab 26", aplikasi.projectile)],
    "Interactive Visualization": [
        ("Batik Generator", "Bab 15, 20", visual.batik),
        ("Polar & Parametrik", "Bab 20, 24", visual.polar_parametric),
        ("Solid of Revolution (3D)", "Bab 15.2", visual.solid_revolution),
        ("Surface & Tangent Plane", "Bab 21", visual.surface_plane),
        ("Vector Field Explorer", "Bab 24", visual.vector_field)],
    "Belajar": [
        ("Learning Feedback", "Bab 7, 27", belajar.learning_feedback),
        ("Worked Examples", "Bab 14.1", belajar.worked_examples),
        ("Practice and Quiz", "Bab 27, 30", belajar.quiz)],
}


import re as _re

PENULIS, NIM = "Rahayu Ravita", "202024001"


def _slug(s):
    return _re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _wrap(fn):
    def run():
        try:
            fn()
        except Exception as exc:  # jaring pengaman terakhir
            st.error(f"Terjadi kesalahan pada halaman ini: {exc}")
    return run


def beranda():
    st.title("Smart Calculus with Python")
    st.write("Dasbor pendamping buku *Calculus with Python*: setiap alat "
             "menghidupkan satu bab, dari limit sampai persamaan diferensial.")
    st.markdown(f"**{PENULIS}**  \nNIM {NIM}  \nS1 Pendidikan Matematika UKSW, 2026")
    st.divider()
    groups = [g for g in MENU if g != "Beranda"]
    for row in range(0, len(groups), 3):
        cols = st.columns(3, gap="medium")
        for col, g in zip(cols, groups[row:row + 3]):
            with col.container(border=True):
                st.subheader(g)
                for n, b, _ in MENU[g]:
                    st.page_link(PAGES[n], label=f"{n}  ({b})", use_container_width=True)


PAGES = {}


def main():
    st.set_page_config(page_title="Smart Calculus with Python", layout="wide")
    nav = {}
    for g, items in MENU.items():
        for n, b, fn in items:
            if fn is None:
                p = st.Page(beranda, title="Beranda", url_path="beranda", default=True)
            else:
                p = st.Page(_wrap(fn), title=n, url_path=_slug(n))
            PAGES[n] = p
            nav.setdefault(g, []).append(p)
    with st.sidebar:
        st.markdown("**Smart Calculus with Python**")
        st.caption(f"{PENULIS}  \nNIM {NIM}")
    st.navigation(nav, position="sidebar", expanded=False).run()


main()
