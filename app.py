import streamlit as st
import numpy as np
from scipy import stats
import os

# Page configuration
st.set_page_config(page_title="Hypothesis Testing App", layout="wide")

# Title
st.title("📊 Hypothesis Testing App")

with st.sidebar:
    st.info("""
    ### Important Notice
    This tool performs statistical hypothesis tests based on the information you provide.

    All results assume:
    - Inputs are entered correctly.
    - The correct test type is selected.
    - The appropriate test (Z-test or T-test) is used.

    A basic understanding of statistical concepts is recommended to interpret the results accurately.

    This app is intended for educational and exploratory use.
    """)

# Create tabs for z-test and t-test
tab1, tab2 = st.tabs(["Z-Test", "T-Test"])

# ==================== Z-TEST TAB ====================
with tab1:
    st.header("Z-Test")
    
    # Information text
    st.info("""
    **When to use a Z-Test:**
    - You know the population standard deviation (σ) or population variance (σ²)
    - Sample size is at least 30 (n ≥ 30)
    
    **Note:** If no alpha (α) is provided, 0.05 will be used as default.
    """)
    
    # Create two columns for input and results
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Input Parameters")
        
        # Test type selection
        test_type_z = st.selectbox(
            "Select Test Type",
            ["Two-tailed", "Left-tailed", "Right-tailed"],
            key="z_test_type"
        )
        
        # Population mean
        mu_z = st.number_input("μ (Population Mean)", value=None, format="%.4f", key="mu_z")
        
        # Sigma and sigma_square with validation
        col_sigma1, col_sigma2 = st.columns(2)
        with col_sigma1:
            sigma_z = st.number_input("σ (Std Dev)", value=None, format="%.4f", key="sigma_z", min_value=0.0)
        with col_sigma2:
            sigma_square_z = st.number_input("σ² (Variance)", value=None, format="%.4f", key="sigma_square_z", min_value=0.0)
        
        # Sample size
        n_z = st.number_input("n (Sample Size)", value=None, format="%d", step=1, key="n_z", min_value=1)
        
        # Sample mean
        x_bar_z = st.number_input("X̄ (Sample Mean)", value=None, format="%.4f", key="x_bar_z")
        
        # Alpha (optional)
        alpha_z = st.number_input("α (Significance Level - Optional)", value=0.05, format="%.4f", key="alpha_z", min_value=0.0, max_value=1.0)
        
        # Run test button
        run_z_test = st.button("Run Test", key="run_z_test")
    
    with col2:
        if run_z_test:
            # Validation
            errors = []
            
            if mu_z is None:
                errors.append("Population mean (μ) is required")
            
            if sigma_z is not None and sigma_square_z is not None and sigma_z != 0 and sigma_square_z != 0:
                errors.append("Please provide only one: σ (standard deviation) OR σ² (variance), not both")
            elif sigma_z is None and sigma_square_z is None:
                errors.append("Population standard deviation (σ) or variance (σ²) is required")
            elif sigma_z == 0 and sigma_square_z == 0:
                errors.append("Population standard deviation (σ) or variance (σ²) is required")
            
            if n_z is None:
                errors.append("Sample size (n) is required")
            
            if x_bar_z is None:
                errors.append("Sample mean (X̄) is required")
            
            if errors:
                st.error("⚠️ Missing Information:")
                for error in errors:
                    st.write(f"- {error}")
                st.warning("Please fill in all required information. If you don't have the data, more information is needed to proceed.")
            else:
                # Calculate sigma if variance is provided
                if sigma_z is None or sigma_z == 0:
                    sigma_final_z = np.sqrt(sigma_square_z)
                else:
                    sigma_final_z = sigma_z
                
                st.subheader("Test Results")
                
                # Step 1: Calculate Standard Error
                st.write("**Step 1: Calculate Standard Error**")
                se_z = sigma_final_z / np.sqrt(n_z)
                st.latex(r"SE = \frac{\sigma}{\sqrt{n}} = \frac{" + f"{sigma_final_z:.4f}" + r"}{\sqrt{" + f"{n_z}" + r"}} = " + f"{se_z:.4f}")
                
                # Step 2: Calculate Z-score
                st.write("**Step 2: Calculate Z-Score**")
                z_score = (x_bar_z - mu_z) / se_z
                st.latex(r"z = \frac{\bar{X} - \mu}{SE} = \frac{" + f"{x_bar_z:.4f} - {mu_z:.4f}" + r"}{" + f"{se_z:.4f}" + r"} = " + f"{z_score:.4f}")
                
                st.write("---")
                
                # Create two sub-columns for critical value and p-value approaches
                subcol1, subcol2 = st.columns(2)
                
                with subcol1:
                    st.write("### Critical Value Approach")
                    
                    # Calculate critical value based on test type
                    if test_type_z == "Two-tailed":
                        z_critic = stats.norm.ppf(1 - alpha_z/2)
                        st.write(f"**Critical Values:** ±{z_critic:.4f}")
                        
                        # Decision
                        if abs(z_score) > z_critic:
                            conclusion_cv = f"**Reject H₀**: |z| = {abs(z_score):.4f} > {z_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: |z| = {abs(z_score):.4f} ≤ {z_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    elif test_type_z == "Left-tailed":
                        z_critic = stats.norm.ppf(alpha_z)
                        st.write(f"**Critical Value:** {z_critic:.4f}")
                        
                        # Decision
                        if z_score < z_critic:
                            conclusion_cv = f"**Reject H₀**: z = {z_score:.4f} < {z_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: z = {z_score:.4f} ≥ {z_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    else:  # Right-tailed
                        z_critic = stats.norm.ppf(1 - alpha_z)
                        st.write(f"**Critical Value:** {z_critic:.4f}")
                        
                        # Decision
                        if z_score > z_critic:
                            conclusion_cv = f"**Reject H₀**: z = {z_score:.4f} > {z_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: z = {z_score:.4f} ≤ {z_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    st.write(conclusion_cv)

                    # Show image ONLY if rejecting H0
                    if decision_cv == "reject":
                        img_map = {
                            "Two-tailed": "two_tail_test.png",
                            "Left-tailed": "left_test.png",
                            "Right-tailed": "right_test.png"
                        }
                        img_path = img_map[test_type_z]
                        if os.path.exists(img_path):
                            st.image(img_path, caption=f"{test_type_z} rejection region")
                
                with subcol2:
                    st.write("### P-Value Approach")
                    
                    # Calculate p-value based on test type
                    if test_type_z == "Two-tailed":
                        p_value = 2 * (1 - stats.norm.cdf(abs(z_score)))
                    elif test_type_z == "Left-tailed":
                        p_value = stats.norm.cdf(z_score)
                    else:  # Right-tailed
                        p_value = 1 - stats.norm.cdf(z_score)
                    
                    st.write(f"**P-Value:** {p_value:.4f}")
                    
                    st.info(f"**Interpretation:** The p-value represents the probability of observing a sample mean as extreme as {x_bar_z:.4f} (or more extreme) under the assumption that the null hypothesis is true.")
                    
                    # Decision
                    if p_value < alpha_z:
                        conclusion_pv = f"**Reject H₀**: p-value = {p_value:.4f} < α = {alpha_z:.4f}"
                        decision_pv = "reject"
                    else:
                        conclusion_pv = f"**Fail to Reject H₀**: p-value = {p_value:.4f} ≥ α = {alpha_z:.4f}"
                        decision_pv = "fail_to_reject"
                    
                    st.write(conclusion_pv)

            # ================= FINAL CONCLUSION BOX =================
                st.write("---")
                final_decision_text = (
                    f"### 🎯 **Final Decision:**\n"
                    f"Based on the test, we **{decision_pv.replace('_', ' ')} the null hypothesis**.\n\n"
                    f"- Test Statistic (z): **{z_score:.4f}**\n"
                    f"- p-value: **{p_value:.4f}**\n"
                    f"- Significance level α = **{alpha_z:.4f}**"
                )

                if decision_pv == "reject":
                    st.error(final_decision_text)
                else:
                    st.success(final_decision_text)


# ==================== T-TEST TAB ====================
with tab2:
    st.header("T-Test")
    
    # Information text
    st.info("""
    **When to use a T-Test:**
    - Population standard deviation (σ) is unknown (You use the sample standard deviation (s) instead)
    - OR sample size is less than 30 (n < 30) 
    
    **Note:** If no alpha (α) is provided, 0.05 will be used as default.
    """)
    
    # Create two columns for input and results
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Input Parameters")
        
        # Test type selection
        test_type_t = st.selectbox(
            "Select Test Type",
            ["Two-tailed", "Left-tailed", "Right-tailed"],
            key="t_test_type"
        )
        
        # Population mean
        mu_t = st.number_input("μ (Population Mean)", value=None, format="%.4f", key="mu_t")
        
        # Sample standard deviation and variance with validation
        #st.write("**Std Dev / Variance (use sample values if population values are unknown):**")

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            s_t = st.number_input("σ (Population Std Dev)", value=None, format="%.4f", key="s_t", min_value=0.0)
        with col_s2:
            s_square_t = st.number_input("σ² (Population Variance)", value=None, format="%.4f", key="s_square_t", min_value=0.0)

        st.caption("Note: If σ and σ² is unknown, use sample's std dev or variance as its estimate, respectively.")

        # Sample size
        n_t = st.number_input("n (Sample Size)", value=None, format="%d", step=1, key="n_t", min_value=1)
        
        # Sample mean
        x_bar_t = st.number_input("X̄ (Sample Mean)", value=None, format="%.4f", key="x_bar_t")
        
        # Alpha (optional)
        alpha_t = st.number_input("α (Significance Level - Optional)", value=0.05, format="%.4f", key="alpha_t", min_value=0.0, max_value=1.0)
        
        # Run test button
        run_t_test = st.button("Run Test", key="run_t_test")
    
    with col2:
        if run_t_test:
            # Validation
            errors = []
            
            if mu_t is None:
                errors.append("Population mean (μ) is required")
            
            if s_t is not None and s_square_t is not None and s_t != 0 and s_square_t != 0:
                errors.append("Please provide only one: s (sample standard deviation) OR s² (sample variance), not both")
            elif s_t is None and s_square_t is None:
                errors.append("Sample standard deviation (s) or sample variance (s²) is required")
            elif s_t == 0 and s_square_t == 0:
                errors.append("Sample standard deviation (s) or sample variance (s²) is required")
            
            if n_t is None:
                errors.append("Sample size (n) is required")
            
            if x_bar_t is None:
                errors.append("Sample mean (X̄) is required")
            
            if errors:
                st.error("⚠️ Missing Information:")
                for error in errors:
                    st.write(f"- {error}")
                st.warning("Please fill in all required information. If you don't have the data, more information is needed to proceed.")
            else:
                # Calculate s if variance is provided
                if s_t is None or s_t == 0:
                    s_final_t = np.sqrt(s_square_t)
                else:
                    s_final_t = s_t
                
                st.subheader("Test Results")
                
                # Calculate degrees of freedom
                df = n_t - 1
                st.write(f"**Degrees of Freedom:** df = n - 1 = {n_t} - 1 = {df}")
                
                # Step 1: Calculate Standard Error
                st.write("**Step 1: Calculate Standard Error**")
                se_t = s_final_t / np.sqrt(n_t)
                st.latex(r"SE = \frac{s}{\sqrt{n}} = \frac{" + f"{s_final_t:.4f}" + r"}{\sqrt{" + f"{n_t}" + r"}} = " + f"{se_t:.4f}")
                
                # Step 2: Calculate T-score
                st.write("**Step 2: Calculate T-Score**")
                t_score = (x_bar_t - mu_t) / se_t
                st.latex(r"t = \frac{\bar{X} - \mu}{SE} = \frac{" + f"{x_bar_t:.4f} - {mu_t:.4f}" + r"}{" + f"{se_t:.4f}" + r"} = " + f"{t_score:.4f}")
                
                st.write("---")
                
                # Create two sub-columns for critical value and p-value approaches
                subcol1, subcol2 = st.columns(2)
                
                with subcol1:
                    st.write("### Critical Value Approach")
                    
                    # Calculate critical value based on test type
                    if test_type_t == "Two-tailed":
                        t_critic = stats.t.ppf(1 - alpha_t/2, df)
                        st.write(f"**Critical Values:** ±{t_critic:.4f}")
                        
                        # Decision
                        if abs(t_score) > t_critic:
                            conclusion_cv = f"**Reject H₀**: |t| = {abs(t_score):.4f} > {t_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: |t| = {abs(t_score):.4f} ≤ {t_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    elif test_type_t == "Left-tailed":
                        t_critic = stats.t.ppf(alpha_t, df)
                        st.write(f"**Critical Value:** {t_critic:.4f}")
                        
                        # Decision
                        if t_score < t_critic:
                            conclusion_cv = f"**Reject H₀**: t = {t_score:.4f} < {t_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: t = {t_score:.4f} ≥ {t_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    else:  # Right-tailed
                        t_critic = stats.t.ppf(1 - alpha_t, df)
                        st.write(f"**Critical Value:** {t_critic:.4f}")
                        
                        # Decision
                        if t_score > t_critic:
                            conclusion_cv = f"**Reject H₀**: t = {t_score:.4f} > {t_critic:.4f}"
                            decision_cv = "reject"
                        else:
                            conclusion_cv = f"**Fail to Reject H₀**: t = {t_score:.4f} ≤ {t_critic:.4f}"
                            decision_cv = "fail_to_reject"
                    
                    st.write(conclusion_cv)

                    # Show image ONLY if rejecting H0
                    if decision_cv == "reject":
                        img_map = {
                            "Two-tailed": "two_tail_test.png",
                            "Left-tailed": "left_test.png",
                            "Right-tailed": "right_test.png"
                        }
                        img_path = img_map[test_type_t]
                        if os.path.exists(img_path):
                            st.image(img_path, caption=f"{test_type_t} rejection region")

                with subcol2:
                    st.write("### P-Value Approach")
                    
                    # Calculate p-value based on test type
                    if test_type_t == "Two-tailed":
                        p_value = 2 * (1 - stats.t.cdf(abs(t_score), df))
                    elif test_type_t == "Left-tailed":
                        p_value = stats.t.cdf(t_score, df)
                    else:  # Right-tailed
                        p_value = 1 - stats.t.cdf(t_score, df)
                    
                    st.write(f"**P-Value:** {p_value:.4f}")
                    
                    st.info(f"**Interpretation:** The p-value represents the probability of observing a sample mean as extreme as {x_bar_t:.4f} (or more extreme) under the assumption that the null hypothesis is true.")
                    
                    # Decision
                    if p_value < alpha_t:
                        conclusion_pv = f"**Reject H₀**: p-value = {p_value:.4f} < α = {alpha_t:.4f}"
                        decision_pv = "reject"
                    else:
                        conclusion_pv = f"**Fail to Reject H₀**: p-value = {p_value:.4f} ≥ α = {alpha_t:.4f}"
                        decision_pv = "fail_to_reject"
                    
                    st.write(conclusion_pv)

            # ================= FINAL CONCLUSION BOX =================
            st.write("---")
            final_decision_text = (
                f"### 🎯 **Final Decision:**\n"
                f"Based on the test, we **{decision_pv.replace('_', ' ')} the null hypothesis**.\n\n"
                f"- Test Statistic (t): **{t_score:.4f}**\n"
                f"- df = **{df}**\n"
                f"- p-value: **{p_value:.4f}**\n"
                f"- Significance level α = **{alpha_t:.4f}**"
            )

            if decision_pv == "reject":
                st.error(final_decision_text)
            else:
                st.success(final_decision_text)

