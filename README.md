# 🎬 Movie Recommendation System

## 📌 Overview

This project is a **Content-Based Movie Recommendation System** built using Machine Learning techniques.
It recommends movies similar to a given movie based on their storyline (overview).

---

## 🎯 Features

* Recommend top 5 similar movies
* Uses movie **overview (text data)**
* Fast and simple implementation
* Command-line based interaction

---

## 🧠 How It Works

The system follows these steps:

1. Load movie dataset
2. Clean the data (handle missing values)
3. Convert text into numerical vectors using **TF-IDF**
4. Compute similarity between movies using **cosine similarity**
5. Recommend movies with highest similarity scores

---

## 🛠️ Technologies Used

* Python
* Pandas
* Scikit-learn

---

## 📊 Dataset

Dataset used: TMDB 5000 Movie Dataset

Download from:
https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

Place the file in:

```
D:\ML_Project\tmdb_5000_movies.csv
```

---

## ⚙️ Installation

Install required libraries:

```bash
pip install pandas scikit-learn
```

---

## ▶️ Usage

Run the Python file:

```bash
python movie_recommender.py
```

Enter a movie name:

```
Avatar
```

---

## 📈 Example Output

```
🎬 Top 5 movies similar to 'Avatar':

✔ Guardians of the Galaxy  
✔ Star Trek  
✔ Interstellar  
✔ The Martian  
✔ John Carter  
```

---

## 📂 Project Structure

```
Movie-Recommender/
│── movie_recommender.py
│── README.md
│── tmdb_5000_movies.csv
```

---

## 🎓 Project Explanation

This project uses a **content-based filtering approach**.
It compares movie descriptions and finds similarity between them.
Movies with similar content are recommended.

---

## 🚀 Future Improvements

* Add GUI (Flask or Streamlit)
* Include genres and cast for better accuracy
* Add movie posters and ratings
* Deploy as a web application

---

## 👨‍💻 Author

Your Name

---

## ⭐ Conclusion

This project demonstrates how Machine Learning can be used to build a simple recommendation system similar to platforms like Netflix.

---