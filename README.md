# Spotify Music Recommendation System

## Overview

This project is a Spotify-like Music Recommendation System built using Machine Learning.

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* FastAPI

## Features

* User-Based Collaborative Filtering
* Cosine Similarity
* Personalized Song Recommendations
* Streamlit Web Interface
* FastAPI API

## Dataset

Spotify Playlist Dataset from Kaggle

## Project Workflow

Dataset → Data Cleaning → User-Song Matrix → Cosine Similarity → Recommendation Engine → Streamlit UI

## Run Project

Install dependencies:

pip install -r requirements.txt

Run Streamlit:

streamlit run streamlit_app.py

Run FastAPI:

uvicorn app:app --reload
