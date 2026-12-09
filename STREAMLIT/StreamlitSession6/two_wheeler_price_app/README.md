# Used Two-Wheeler Price Estimator

Estimates the price of a used two-wheeler from its age, kilometres driven, engine size and number of owners.

Live app: ADD YOUR STREAMLIT COMMUNITY CLOUD URL HERE

## Run it on your computer

```
python -m venv fresh_env
fresh_env\Scripts\activate        (Windows)
source fresh_env/bin/activate     (Mac / Linux)
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Run train_model.py inside the new environment so the saved model matches the installed scikit-learn version.
