#main.py
import random
import requests
from bs4 import BeautifulSoup

# crawl IMDB Top 250 and randomly select a movie

URL = 'https://www.imdb.com/chart/top'

def main():
    response = requests.get(URL, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    })

    soup = BeautifulSoup(response.text, 'html.parser')

    # updated selectors (IMDB changed layout)
    movietags = soup.select('li.ipc-metadata-list-summary-item')
    inner_movietags = [tag.select_one('h3') for tag in movietags if tag.select_one('h3')]
    ratingtags = soup.select('.ipc-rating-star--rating')

    def get_year(movie_tag):
        year_tag = movie_tag.select_one('.cli-title-metadata-item')
        year = year_tag.text if year_tag else "N/A"
        return year

    years = [get_year(tag) for tag in movietags]
    actors_list = ["Unknown" for _ in movietags]  # IMDb hides actors on main chart page
    titles = [tag.text.strip() for tag in inner_movietags]
    ratings = [float(tag.text) if tag.text.replace('.', '', 1).isdigit() else 0.0 for tag in ratingtags]

    n_movies = len(titles)
    print(f"Movies found: {n_movies}")

    if n_movies == 0:
        print("⚠️ No movies found — IMDb layout may have changed.")
        return

    while(True):
        idx = random.randrange(0, n_movies)
        
        print(f'{titles[idx]} ({years[idx]}), Rating: {ratings[idx]:.1f}, Starring: {actors_list[idx]}')

        # comment the next line out to test user input with docker run -t -i

        user_input = input('Do you want another movie (y/[n])? ')
        if user_input != 'y':
            break
    

if __name__ == '__main__':
    main()