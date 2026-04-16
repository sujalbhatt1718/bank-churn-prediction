import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# Suppress annoying warnings from scikit-learn or pandas
warnings.filterwarnings('ignore')

# 1. Load the saved model and preprocessor
# (Make sure train.py has been run and these files exist!)
preprocessor = joblib.load('preprocessor.pkl')
model = joblib.load('model.pkl')

# 2. Build the Streamlit UI
st.title("🏦 Bank Customer Churn Predictor")
st.write("Enter the customer's details below to predict if they will leave the bank.")

# Create input fields for the user
col1, col2 = st.columns(2)

with col1:
    credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=600)
    age = st.number_input("Age", min_value=18, max_value=100, value=35)
    tenure = st.number_input("Tenure (Years with bank)", min_value=0, max_value=10, value=5)
    balance = st.number_input("Account Balance ($)", min_value=0.0, value=50000.0)
    geography = st.selectbox("Geography", ["France", "Spain", "Germany"])

with col2:
    num_products = st.number_input("Number of Products", min_value=1, max_value=4, value=1)
    has_crcard = st.selectbox("Has Credit Card?", [1, 0])
    is_active_member = st.selectbox("Is Active Member?", [1, 0])
    estimated_salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=60000.0)
    gender = st.selectbox("Gender", ["Male", "Female"])

# 3. Create a prediction button
if st.button("Predict Churn"):
    
    # Pack the user inputs into a DataFrame
    input_data = pd.DataFrame({
        'CreditScore': [credit_score],
        'Geography': [geography],
        'Gender': [gender],
        'Age': [age],
        'Tenure': [tenure],
        'Balance': [balance],
        'NumOfProducts': [num_products],
        'HasCrCard': [has_crcard],
        'IsActiveMember': [is_active_member],
        'EstimatedSalary': [estimated_salary]
    })
    
    # Process the input using the saved preprocessor
    processed_data = preprocessor.transform(input_data)
    
    # Make the prediction AND get probabilities
    prediction = model.predict(processed_data)
    probabilities = model.predict_proba(processed_data)[0] # Get probabilities for [Stay, Churn]
    
    # Display results
    st.markdown("---")
    if prediction[0] == 1:
        st.error(f"⚠️ Prediction: This customer is LIKELY TO CHURN ({probabilities[1]*100:.1f}% probability).")
    else:
        st.success(f"✅ Prediction: This customer is LIKELY TO STAY ({probabilities[0]*100:.1f}% probability).")
        
    # 4. Data Visualization with Seaborn & Matplotlib
    st.subheader("Prediction Probability Breakdown")
    
    # Create the figure
    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Plot a seaborn barplot
    sns.barplot(
        x=['Stay (0)', 'Churn (1)'], 
        y=probabilities, 
        palette=['#2ecc71', '#e74c3c'], # Green for stay, Red for churn
        ax=ax
    )
    
    # Format the graph
    ax.set_ylabel('Probability')
    ax.set_ylim(0, 1.1) # Set Y-axis from 0 to 1 (100%)
    ax.set_title('Model Confidence', fontsize=14)
    
    # Render the matplotlib figure in Streamlit
    st.pyplot(fig)