---
name: "senior-data-scientist"
description: "世界级的资深数据科学家技能，专注于统计建模、实验设计、因果推断和预测分析。涵盖 A/B 测试（样本量计算、双比例 z 检验、Bonferroni 校正）、双重差分法 (DiD)、特征工程流水线 (Scikit-learn, XGBoost)、交叉验证模型评估 (AUC-ROC, AUC-PR, SHAP) 以及 MLflow 实验追踪 —— 使用 Python (NumPy, Pandas, Scikit-learn)、R 和 SQL。适用于设计或分析对照实验、构建和评估分类或回归模型、对观察数据进行因果分析、为结构化表格数据集设计特征，或将统计结果转化为数据驱动的业务决策。"
---

# 资深数据科学家

用于生产级 AI/ML/数据系统的世界级资深数据科学家技能。

## 核心工作流

### 1. 设计 A/B 测试

```python
import numpy as np
from scipy import stats

def calculate_sample_size(baseline_rate, mde, alpha=0.05, power=0.8):
    """
    计算每个变体所需的样本量。
    baseline_rate: 当前转化率（例如 0.10）
    mde: 最小可检测效应（相对值，例如 0.05 = 5% 的提升）
    """
    p1 = baseline_rate
    p2 = baseline_rate * (1 + mde)
    effect_size = abs(p2 - p1) / np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / 2)
    z_alpha = stats.norm.ppf(1 - alpha / 2)
    z_beta = stats.norm.ppf(power)
    n = ((z_alpha + z_beta) / effect_size) ** 2
    return int(np.ceil(n))

def analyze_experiment(control, treatment, alpha=0.05):
    """
    运行双比例 z 检验并返回结构化结果。
    control/treatment: 包含 'conversions'（转化数）和 'visitors'（访客数）的字典。
    """
    p_c = control["conversions"] / control["visitors"]
    p_t = treatment["conversions"] / treatment["visitors"]
    pooled = (control["conversions"] + treatment["conversions"]) / (control["visitors"] + treatment["visitors"])
    se = np.sqrt(pooled * (1 - pooled) * (1 / control["visitors"] + 1 / treatment["visitors"]))
    z = (p_t - p_c) / se
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    ci_low = (p_t - p_c) - stats.norm.ppf(1 - alpha / 2) * se
    ci_high = (p_t - p_c) + stats.norm.ppf(1 - alpha / 2) * se
    return {
        "lift": (p_t - p_c) / p_c,
        "p_value": p_value,
        "significant": p_value < alpha,
        "ci_95": (ci_low, ci_high),
    }

# --- 实验核对表 ---
# 1. 定义一个主要指标并预注册次要指标。
# 2. 在开始之前计算样本量：calculate_sample_size(0.10, 0.05)
# 3. 在用户层级（而非会话层级）进行随机化以避免泄露。
# 4. 运行至少 1 个完整的业务周期（通常为 2 周）。
# 5. 检查样本比例失配 (SRM)：abs(n_control - n_treatment) / expected < 0.01
# 6. 使用 analyze_experiment() 进行分析并报告提升度 + 置信区间 (CI)，而不只是 p 值。
# 7. 如果测试多个指标，应用 Bonferroni 校正：alpha / n_metrics
```

### 2. 构建特征工程流水线

```python
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer

def build_feature_pipeline(numeric_cols, categorical_cols, date_cols=None):
    """
    为结构化表格数据返回一个准备好拟合的 ColumnTransformer。
    """
    numeric_pipeline = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale",  StandardScaler()),
    ])
    categorical_pipeline = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("encode", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    transformers = [
        ("num", numeric_pipeline, numeric_cols),
        ("cat", categorical_pipeline, categorical_cols),
    ]
    return ColumnTransformer(transformers, remainder="drop")

def add_time_features(df, date_col):
    """从日期时间列提取周期性和滞后特征。"""
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col])
    df["dow_sin"] = np.sin(2 * np.pi * df[date_col].dt.dayofweek / 7)
    df["dow_cos"] = np.cos(2 * np.pi * df[date_col].dt.dayofweek / 7)
    df["month_sin"] = np.sin(2 * np.pi * df[date_col].dt.month / 12)
    df["month_cos"] = np.cos(2 * np.pi * df[date_col].dt.month / 12)
    df["is_weekend"] = (df[date_col].dt.dayofweek >= 5).astype(int)
    return df

# --- 特征工程核对表 ---
# 1. 切勿在完整数据集上拟合转换器 —— 在训练集上拟合，转换测试集。
# 2. 在缩放之前对右偏数值特征进行对数转换。
# 3. 对于高基数分类变量（>50 个类别），使用目标编码或嵌入。
# 4. 在训练/测试拆分之前生成滞后/滚动特征以避免泄露。
# 5. 在代码旁记录每个特征的业务含义。
```

### 3. 训练、评估和选择预测模型

```python
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import make_scorer, roc_auc_score, average_precision_score
import xgboost as xgb
import mlflow

SCORERS = {
    "roc_auc":  make_scorer(roc_auc_score, needs_proba=True),
    "avg_prec": make_scorer(average_precision_score, needs_proba=True),
}

def evaluate_model(model, X, y, cv=5):
    """
    交叉验证并返回每个评分器的 均值 ± 标准差。
    对分类任务使用 StratifiedKFold 以保持类别平衡。
    """
    cv_results = cross_validate(
        model, X, y,
        cv=StratifiedKFold(n_splits=cv, shuffle=True, random_state=42),
        scoring=SCORERS,
        return_train_score=True,
    )
    summary = {}
    for metric in SCORERS:
        test_scores = cv_results[f"test_{metric}"]
        summary[metric] = {"mean": test_scores.mean(), "std": test_scores.std()}
        # 标记过拟合：训练得分与测试得分之间存在较大差距
        train_mean = cv_results[f"train_{metric}"].mean()
        summary[metric]["overfit_gap"] = train_mean - test_scores.mean()
    return summary

def train_and_log(model, X_train, y_train, X_test, y_test, run_name):
    """训练模型并将所有产出物记录到 MLflow。"""
    with mlflow.start_run(run_name=run_name):
        model.fit(X_train, y_train)
        proba = model.predict_proba(X_test)[:, 1]
        metrics = {
            "roc_auc":  roc_auc_score(y_test, proba),
            "avg_prec": average_precision_score(y_test, proba),
        }
        mlflow.log_params(model.get_params())
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, "model")
        return metrics

# --- 模型评估核对表 ---
# 1. 对于不平衡数据集，务必在报告 AUC-ROC 的同时报告 AUC-PR。
# 2. 检查 overfit_gap > 0.05，将其作为过拟合的警示信号。
# 3. 在投入生产使用之前校准概率（Platt 缩放 / 保序回归）。
# 4. 计算 SHAP 值以验证特征重要性是否符合业务逻辑。
# 5. 运行基准模型（例如 DummyClassifier）并验证模型优于该基准。
# 6. 将每次运行记录到 MLflow —— 永远不要依赖 notebook 输出进行比较。
```

### 4. 因果推断：双重差分法 (Difference-in-Differences)

```python
import statsmodels.formula.api as smf

def diff_in_diff(df, outcome, treatment_col, post_col, controls=None):
    """
    通过带有可选协变量的 OLS DiD 估计 ATT。
    df 必须包含：outcome（结果）, treatment_col (0/1), post_col (0/1)。
    返回交互项系数 (treatment × post) 及其 p 值。
    """
    covariates = " + ".join(controls) if controls else ""
    formula = (
        f"{outcome} ~ {treatment_col} * {post_col}"
        + (f" + {covariates}" if covariates else "")
    )
    result = smf.ols(formula, data=df).fit(cov_type="HC3")
    interaction = f"{treatment_col}:{post_col}"
    return {
        "att":     result.params[interaction],
        "p_value": result.pvalues[interaction],
        "ci_95":   result.conf_int().loc[interaction].tolist(),
        "summary": result.summary(),
    }

# --- 因果推断核对表 ---
# 1. 在信任 DiD 估计值之前，验证前期平行趋势。
# 2. 使用 HC3 稳健标准误来处理异方差性。
# 3. 对于面板数据，在单位层级聚类标准误（在 fit 中添加 groups= 参数）。
# 4. 如果各组在基线时存在差异，考虑使用倾向评分匹配。
# 5. 报告 ATT（处理组平均处理效应）及其置信区间，而不只是统计显著性。
```

## 参考文档

- **统计方法:** `references/statistical_methods_advanced.md`
- **实验设计框架:** `references/experiment_design_frameworks.md`
- **特征工程模式:** `references/feature_engineering_patterns.md`

## 常用命令

```bash
# 测试与 Lint
python -m pytest tests/ -v --cov=src/
python -m black src/ && python -m pylint src/

# 训练与评估
python scripts/train.py --config prod.yaml
python scripts/evaluate.py --model best.pth

# 部署
docker build -t service:v1 .
kubectl apply -f k8s/
helm upgrade service ./charts/

# 监控与健康检查
kubectl logs -f deployment/service
python scripts/health_check.py
```
