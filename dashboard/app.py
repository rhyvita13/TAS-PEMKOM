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


def main():
    st.set_page_config(page_title="Smart Calculus with Python", layout="wide")
    st.sidebar.title("SMART CALCULUS WITH PYTHON")
    group = st.sidebar.selectbox("Menu", list(MENU), key="grp")
    items = MENU[group]
    name = st.sidebar.radio("Halaman", [i[0] for i in items], key="pg_" + group)
    _, bab, fn = next(i for i in items if i[0] == name)
    if fn is None:
        st.title("SMART CALCULUS WITH PYTHON")
        st.write("Dasbor pendamping buku Kalkulus dengan Python. Pilih menu di sidebar.")
        for g, its in MENU.items():
            if g != "Beranda":
                st.markdown(f"**{g}**: " + ", ".join(f"{n} ({b})" for n, b, _ in its))
        return
    try:
        fn()
    except Exception as exc:  # jaring pengaman terakhir
        st.error(f"Terjadi kesalahan pada halaman ini: {exc}")


main()
