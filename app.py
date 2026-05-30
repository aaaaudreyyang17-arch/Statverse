import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.figure_factory as ff
from scipy.stats import norm

# 页面配置
st.set_page_config(page_title="StatVerse - 统计学概念交互视界", layout="wide")

# 标题与介绍
st.title("🔬 StatVerse: 统计学概念交互视界")
st.markdown("---")

# 侧边栏导航
st.sidebar.header("导航栏")
page = st.sidebar.radio("选择要探索的概念：", ["大数定律 (LLN)", "中心极限定理 (CLT)", "P值与假设检验 (Hypothesis Testing)"])

# ==================== M1: 大数定律 ====================
if page == "大数定律 (LLN)":
    st.header("🪙 大数定律 (LLN) 掷硬币马拉松")
    st.info("💡 **统计学小知识**：大数定律告诉我们，当试验次数足够多时，事件发生的频率会无限接近于它的理论概率。单个事件是随机的，群体是确定的！")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.subheader("参数控制")
        n_trials = st.slider("选择最大投掷次数 (N)", min_value=100, max_value=10000, value=1000, step=100)
        p_true = st.slider("设定硬币正面朝上的理论概率", min_value=0.1, max_value=0.9, value=0.5, step=0.05)
        start_btn = st.button("开始疯狂掷硬币 🚀")

    with col2:
        if start_btn:
            experiments = np.random.binomial(1, p_true, n_trials)
            cum_successes = np.cumsum(experiments)
            trials_idx = np.arange(1, n_trials + 1)
            cum_proportions = cum_successes / trials_idx
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=trials_idx, y=cum_proportions, mode='lines', name='累计正面频率', line=dict(color='#1f77b4', width=2)))
            fig.add_trace(go.Scatter(x=[1, n_trials], y=[p_true, p_true], mode='lines', name='理论概率基准线', line=dict(color='red', width=2, dash='dash')))
            fig.update_layout(title=f"正面朝上的累计频率收敛曲线", xaxis_title="投掷次数", yaxis_title="累计频率", yaxis=dict(range=[0, 1]), template="plotly_white")
            st.plotly_chart(fig, use_container_width=True)
            st.success(f"🎉 模拟结束！实际频率为 **{cum_proportions[-1]:.4f}**，极其接近理论值 {p_true}！")
        else:
            st.warning("👈 请在左侧调整参数，并点击“开始疯狂掷硬币”按钮查看效果。")

# ==================== M2: 中心极限定理 (CLT) ====================
elif page == "中心极限定理 (CLT)":
    st.header("🎰 中心极限定理 (CLT) 蹦床模拟器")
    st.info("💡 **统计学小知识**：中心极限定理指出，无论总体的分布形状如何，只要每次抽样的样本量 $n$ 足够大，重复抽样得到的样本均值的分布都会趋向于正态分布！")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.subheader("抽样参数设置")
        dist_type = st.selectbox("1. 选择原始总体分布类型：", ["均匀分布 (Uniform)", "指数分布 (Exponential/极度右偏)"])
        n_size = st.slider("2. 选择每次抽样的样本量 (n)", min_value=2, max_value=100, value=5, step=1)
        b_simulations = st.slider("3. 重复抽样次数 (模拟多少次独立抽样)", min_value=200, max_value=5000, value=1000, step=100)
        clt_btn = st.button("启动重复抽样蹦床 🚀")

    with col2:
        if clt_btn:
            if dist_type == "均匀分布 (Uniform)":
                raw_data = np.random.uniform(0, 10, (b_simulations, n_size))
            else:
                raw_data = np.random.exponential(1.0, (b_simulations, n_size))
            
            sample_means = np.mean(raw_data, axis=1)
            
            fig = ff.create_distplot(
                [sample_means], group_labels=['样本均值的分布'], 
                bin_size=(max(sample_means)-min(sample_means))/30,
                show_hist=True, show_rug=False, colors=['#2ca02c']
            )
            fig.update_layout(title=f"【{dist_type}】下均值分布", xaxis_title="样本均值", yaxis_title="密度", template="plotly_white", showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("### ✨ **观察指南**：")
            if n_size < 10:
                st.write("⚠️ 当前 **样本量 $n$ 较小**。均值分布依然受总体形状影响，还没完全变成正态分布。")
            else:
                st.write("🥰 哇！看这里！当前 **样本量 $n$ 已经足够大**。均值分布已经非常对称、非常像**正态分布（钟形曲线）**了！")
        else:
            st.warning("👈 请在左侧选择参数，并点击启动按钮。")

# ==================== M3: P值与假设检验 ====================
elif page == "P值与假设检验 (Hypothesis Testing)":
    st.header("📊 P 值与假设检验动态视觉面板")
    st.info("💡 **统计学小知识**：P 值是在**原假设为真**的条件下，观察到当前样本数据（或更极端数据）发生的概率。显著性水平 $\\alpha$ 是我们愿意承担的‘弃真’风险（第一类错误）。")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.subheader("检验参数设置")
        test_type = st.selectbox("1. 选择检验类型：", ["双尾检验 (Two-tailed)", "右单尾检验 (Right-tailed)", "左单尾检验 (Left-tailed)"])
        alpha = st.slider("2. 设定显著性水平 (α)", min_value=0.01, max_value=0.15, value=0.05, step=0.01)
        z_score = st.slider("3. 设定计算出的检验统计量 (Z 值)", min_value=-4.0, max_value=4.0, value=1.96, step=0.05)
        
    with col2:
        # 生成标准正态分布曲线数据
        x = np.linspace(-4, 4, 500)
        y = norm.pdf(x, 0, 1)
        
        # 计算 P 值和临界值 (Critical value)
        if test_type == "双尾检验 (Two-tailed)":
            p_value = 2 * (1 - norm.cdf(abs(z_score)))
            z_crit = norm.ppf(1 - alpha/2)
            is_significant = abs(z_score) >= z_crit
        elif test_type == "右单尾检验 (Right-tailed)":
            p_value = 1 - norm.cdf(z_score)
            z_crit = norm.ppf(1 - alpha)
            is_significant = z_score >= z_crit
        else:  # 左单尾
            p_value = norm.cdf(z_score)
            z_crit = norm.ppf(alpha)
            is_significant = z_score <= z_crit
            
        # 开始使用 Plotly 画图
        fig = go.Figure()
        
        # 1. 画基础的正态分布曲线
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='标准正态分布 H0', line=dict(color='black', width=2)))
        
        # 2. 渲染拒绝域 (红色区域)
        if test_type == "双尾检验 (Two-tailed)":
            x_red1 = x[x <= -z_crit]
            fig.add_trace(go.Scatter(x=x_red1, y=norm.pdf(x_red1), fill='tozeroy', mode='none', fillcolor='rgba(255, 0, 0, 0.4)', name='拒绝域 (α/2)'))
            x_red2 = x[x >= z_crit]
            fig.add_trace(go.Scatter(x=x_red2, y=norm.pdf(x_red2), fill='tozeroy', mode='none', fillcolor='rgba(255, 0, 0, 0.4)', name='拒绝域 (α/2)', showlegend=False))
        elif test_type == "右单尾检验 (Right-tailed)":
            x_red = x[x >= z_crit]
            fig.add_trace(go.Scatter(x=x_red, y=norm.pdf(x_red), fill='tozeroy', mode='none', fillcolor='rgba(255, 0, 0, 0.4)', name='拒绝域 (α)'))
        else:
            x_red = x[x <= z_crit]
            fig.add_trace(go.Scatter(x=x_red, y=norm.pdf(x_red), fill='tozeroy', mode='none', fillcolor='rgba(255, 0, 0, 0.4)', name='拒绝域 (α)'))
            
        # 3. 标出当前 Z 值的垂直线
        fig.add_shape(type="line", x0=z_score, y0=0, x1=z_score, y1=norm.pdf(z_score), line=dict(color="blue", width=3, dash="dash"))
        
        # 样式调整
        fig.update_layout(
            title=f"假设检验可视化 (当前 Z = {z_score:.2f})",
            xaxis_title="标准分数 (Z-score)", yaxis_title="概率密度",
            template="plotly_white", showlegend=True
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # 4. 输出计算结果与卡片解释
        c1, c2 = st.columns(2)
        with c1:
            st.metric(label="📊 计算出的 P 值 (P-value)", value=f"{p_value:.4f}")
        with c2:
            st.metric(label="🎯 设定的显著性水平 (α)", value=f"{alpha:.2f}")
            
        if is_significant:
            st.success(f"🎉 结论：**拒绝原假设 (Reject H0)**！因为 P值 ({p_value:.4f}) < α ({alpha:.2f})。Z 统计量已经掉进了红色的【拒绝域】内，实验结果在统计学上极其显著！")
        else:
            st.error(f"❌ 结论：**无法拒绝原假设 (Fail to Reject H0)**！因为 P值 ({p_value:.4f}) ≥ α ({alpha:.2f})。Z 统计量未掉进红色拒绝域，说明当前证据不足以推翻原假设。")