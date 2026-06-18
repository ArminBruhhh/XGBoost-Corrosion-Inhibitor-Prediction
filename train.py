import pandas as pd
import numpy as np
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import xgboost as xgb
import matplotlib.pyplot as plt

# ─── Load Data ────────────────────────────────────────────────
df = pd.read_csv("data.csv", index_col=0)

print(f"📊 Number of samples: {len(df)}")
print(f"🔢 Number of features (before removal): {df.shape[1]}\n")

# ─── Remove Redundant Features ────────────────────────────────
df = df.drop(columns=['IP_eV', 'EA_eV', 'X_eV', 'eta_eV'], errors='ignore')

print(f"✅ After removing redundant features: {df.shape[1]} features\n")

# ─── Separate X and y ─────────────────────────────────────────
X = df.drop(columns=['IEexp'])
y = df['IEexp']

# ─── 🧹 CLEAN DATA FROM THE START ─────────────────────────────
print("🧹 Cleaning raw data first...")
mask = ~(y.isna() | np.isinf(y))
y_clean = y[mask]
X_clean = X.loc[y_clean.index]

mask = ~(X_clean.isna().any(axis=1) | np.isinf(X_clean.values).any(axis=1))
X_clean = X_clean[mask]
y_clean = y_clean[mask]

print(f"   Samples after cleaning: {len(y_clean)} (removed {len(y) - len(y_clean)})\n")

# ─── Train/Test Split ─────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X_clean, y_clean, test_size=0.2, random_state=42
)

# ─── XGBoost Model ────────────────────────────────────────────
model = xgb.XGBRegressor(
    n_estimators=100,
    learning_rate=0.05,
    max_depth=3,
    random_state=42,
    subsample=0.8
)

# ─── Training ─────────────────────────────────────────────────
print("🚀 Training model...")
model.fit(X_train.values, y_train.values)
print("✅ Training successful!\n")

# ─── Prediction ───────────────────────────────────────────────
y_pred = model.predict(X_test.values)

# ─── Evaluation ───────────────────────────────────────────────
r2 = r2_score(y_test.values, y_pred)
rmse = np.sqrt(mean_squared_error(y_test.values, y_pred))
mae = mean_absolute_error(y_test.values, y_pred)

print("=" * 50)
print("📈 Model Results (Test Set):")
print(f"   R² Score  : {r2:.4f}")
print(f"   RMSE      : {rmse:.4f}")
print(f"   MAE       : {mae:.4f}")
print("=" * 50)

# ─── Cross-Validation ─────────────────────────────────────────
print(f"\n🔄 Running 5-fold cross-validation...")
cv_scores = cross_val_score(
    model, 
    X_clean.values,
    y_clean.values,
    cv=5, 
    scoring='r2'
)
print(f"   CV R² Score: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")

# ─── Feature Importance ───────────────────────────────────────
feature_importance = pd.DataFrame({
    'feature': X_clean.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print("\n🔥 Top Features:")
print(feature_importance.head(10))

# ─── 📊 CREATE EXCEL FILE ─────────────────────────────────────
print("\n📝 Creating Excel report...")

with pd.ExcelWriter('model_results.xlsx', engine='openpyxl') as writer:
    
    # Sheet 1: Model Scores
    scores_df = pd.DataFrame({
        'Metric': ['R² Score', 'RMSE', 'MAE', 'CV R² Mean', 'CV R² Std'],
        'Value': [r2, rmse, mae, cv_scores.mean(), cv_scores.std()]
    })
    scores_df.to_excel(writer, sheet_name='Scores', index=False)
    
    # Sheet 2: Feature Importance
    feature_importance.to_excel(writer, sheet_name='Feature Importance', index=False)
    
    # Sheet 3: Predictions vs Actual
    predictions_df = pd.DataFrame({
        'Actual': y_test.values,
        'Predicted': y_pred,
        'Error': y_test.values - y_pred,
        'Abs_Error': np.abs(y_test.values - y_pred)
    })
    predictions_df.to_excel(writer, sheet_name='Predictions', index=False)
    
    # Sheet 4: Cross-Validation Details
    cv_details = pd.DataFrame({
        'Fold': [f'Fold {i+1}' for i in range(len(cv_scores))],
        'R² Score': cv_scores
    })
    cv_details.to_excel(writer, sheet_name='CV Details', index=False)
    
    # Sheet 5: Dataset Info
    info_df = pd.DataFrame({
        'Parameter': [
            'Total Samples',
            'Samples After Cleaning',
            'Removed Samples',
            'Training Samples',
            'Test Samples',
            'Number of Features',
            'Model Type'
        ],
        'Value': [
            len(df),
            len(y_clean),
            len(y) - len(y_clean),
            len(X_train),
            len(X_test),
            X_clean.shape[1],
            'XGBoost Regressor'
        ]
    })
    info_df.to_excel(writer, sheet_name='Dataset Info', index=False)

print("✅ Excel file saved: model_results.xlsx")
print("   📑 Sheets: Scores | Feature Importance | Predictions | CV Details | Dataset Info")

# ─── Plot ─────────────────────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.barh(feature_importance['feature'][:10], feature_importance['importance'][:10])
plt.xlabel('Importance')
plt.title('Top 10 Feature Importance')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300)
print("\n💾 Plot saved: feature_importance.png")
