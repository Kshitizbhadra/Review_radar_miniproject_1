import streamlit as st
import joblib
import requests
import re

st.set_page_config(page_title="Review Radar", page_icon="🕵️‍♂️", layout="centered")

#LOAD THE BRAIN
try:
    model = joblib.load('fake_review_model.pkl')
    vectorizer = joblib.load('vectorizer.pkl')
except FileNotFoundError:
    st.error("Model files not found! Please run train.py first.")
    st.stop()

# --- 2. THE EYES (Amazon Scraper) ---
def extract_amazon_details(url):
    match = re.search(r'(?:/dp/|/product/)([a-zA-Z0-9]{10})', url)
    asin = match.group(1) if match else None
    
    country = "US" 
    if ".in/" in url: country = "IN"
    elif ".co.uk/" in url: country = "GB"
    elif ".ca/" in url: country = "CA"
        
    return asin, country

def scrape_amazon_reviews(product_url):
    asin, country = extract_amazon_details(product_url)
    if not asin:
        return ["Error: Could not find a valid Amazon Product ID (ASIN) in the link."]
    
    api_url = "https://real-time-amazon-data.p.rapidapi.com/product-reviews"
    querystring = {"asin": asin, "country": country, "sort_by": "TOP_REVIEWS"}
    
    # Your real Amazon API key is locked in!
    headers = {
        "X-RapidAPI-Key": "75bc951b2fmsh2defccf63c0ef17p1a488djsn6efdbf6915a5",
        "X-RapidAPI-Host": "real-time-amazon-data.p.rapidapi.com"
    }
    
    try:
        response = requests.get(api_url, headers=headers, params=querystring)
        data = response.json()
        real_reviews = []
        reviews_list = data.get('data', {}).get('reviews', [])
        for review in reviews_list:
            review_text = review.get('review_comment', '')
            if review_text:
                real_reviews.append(review_text)
        return real_reviews[:10] if real_reviews else ["Error: Connected to Amazon API, but found 0 reviews."]
    except Exception as e:
        return [f"Error: Failed to fetch reviews from the Amazon API. Details: {e}"]

def scrape_reviews_from_link(product_url):
    """Routes the URL to the correct scraper."""
    url_lower = product_url.lower()
    if "amazon" in url_lower:
        return scrape_amazon_reviews(product_url)
    elif "flipkart" in url_lower:
        return ["Error: Flipkart support is coming soon! Please paste an Amazon link for now."]
    else:
        return ["Error: Please enter a valid Amazon product link."]

# --- 3. THE FACE (CREATIVE UI) ---
# Added some Amazon orange (#FF9900) to the title!
st.markdown("<h1 style='text-align: center; color: #FF9900;'>🕵️‍♂️ Review Radar</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: gray;'>AI-Powered Amazon Fake Review Detector</h4>", unsafe_allow_html=True)
st.write("---")

col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    url = st.text_input("🔗 Paste Amazon Product Link:", placeholder="https://www.amazon.in/dp/B08X...")
    analyze_button = st.button("🚀 Scan Amazon Reviews", use_container_width=True)

if analyze_button:
    if url:
        with st.spinner("🤖 AI is hunting for Amazon reviews..."):
            reviews = scrape_reviews_from_link(url)
            
            if len(reviews) > 0 and reviews[0].startswith("Error"):
                st.error(reviews[0])
            elif len(reviews) == 0:
                st.warning("No reviews found for this product.")
            else:
                fake_count = 0
                real_count = 0
                
                for review in reviews:
                    review_math = vectorizer.transform([review])
                    prediction = model.predict(review_math)[0]
                    if prediction == 'Fake':
                        fake_count += 1
                    else:
                        real_count += 1
                
                trust_score = int((real_count / len(reviews)) * 100)
                
                st.write("---")
                st.markdown("<h3 style='text-align: center;'>Analysis Complete!</h3>", unsafe_allow_html=True)
                st.write("") 
                
                res_col1, res_col2, res_col3 = st.columns(3)
                
                with res_col1:
                    st.metric(label="Total Scanned", value=len(reviews))
                    
                with res_col2:
                    if trust_score >= 70:
                        st.metric(label="Trust Score", value=f"{trust_score}%", delta="Looks Safe!", delta_color="normal")
                    elif trust_score >= 40:
                        st.metric(label="Trust Score", value=f"{trust_score}%", delta="Caution", delta_color="off")
                    else:
                        st.metric(label="Trust Score", value=f"{trust_score}%", delta="Highly Suspicious", delta_color="inverse")
                        
                with res_col3:
                    st.write("**Verdict Breakdown**")
                    st.write(f"🟢 {real_count} Authentic")
                    st.write(f"🔴 {fake_count} Fake")
                
                st.progress(trust_score / 100.0)
                st.write("---")
                
                with st.expander("🔍 Read the reviews we analyzed"):
                    for i, rev in enumerate(reviews):
                        st.info(f"**Review {i+1}:** {rev}")
                        
    else:
        st.warning("Please enter a URL first!")
        