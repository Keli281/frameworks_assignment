# CORD-19 Data Analysis Project

## Overview
This project analyzes metadata from the CORD-19 dataset of COVID-19 research papers. It includes data cleaning, exploration, visualization, and an interactive Streamlit web application.

## Project Structure
- `cord19_analysis.py`: Data loading, cleaning, and analysis script
- `app.py`: Interactive Streamlit web application
- `requirements.txt`: Python dependencies
- `media/`: Generated visualization images

## Key Findings
- Publications skyrocketed in 2020 during the pandemic
- The Journal of Virology published the most COVID-19 research

## How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Run analysis: `python cord19_analysis.py`
3. Launch app: `streamlit run app.py`

## Challenges & Learning

This project presented several beginner challenges, most notably managing Python packages and ensuring the same environment was used for both analysis and the web app. I also learned how to handle missing data in a real-world dataset and the importance of saving processed data for use in other applications.

Through this process, I gained foundational skills in data cleaning with pandas, creating visualizations with matplotlib, and building an interactive web application with Streamlit. The most valuable lesson was understanding the complete workflow from raw data to a finished, shareable product.