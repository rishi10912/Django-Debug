"""
Sample data loading script
Run with: python manage.py shell < load_sample_data.py
"""

from movies.models import Movie, Actor, Genre
from datetime import date

# Create Genres
action = Genre.objects.create(name='Action', description='High-octane action films')
scifi = Genre.objects.create(name='Science Fiction', description='Futuristic and sci-fi films')
drama = Genre.objects.create(name='Drama', description='Dramatic films')
thriller = Genre.objects.create(name='Thriller', description='Suspenseful thrillers')

# Create Actors
actor1 = Actor.objects.create(
    name='Tom Cruise',
    bio='American actor known for action films',
    birth_date=date(1962, 12, 3)
)

actor2 = Actor.objects.create(
    name='Leonardo DiCaprio',
    bio='American actor known for dramatic roles',
    birth_date=date(1974, 11, 11)
)

actor3 = Actor.objects.create(
    name='Keanu Reeves',
    bio='Canadian actor famous for The Matrix',
    birth_date=date(1964, 9, 2)
)

actor4 = Actor.objects.create(
    name='Scarlett Johansson',
    bio='American actress known for Marvel films',
    birth_date=date(1984, 11, 22)
)

actor5 = Actor.objects.create(
    name='Christopher Nolan',
    bio='British-American filmmaker',
    birth_date=date(1970, 7, 30)
)

# Create Movies
movie1 = Movie.objects.create(
    title='The Matrix',
    description='A hacker discovers the nature of reality and his role in the war against its controllers.',
    release_date=date(1999, 3, 31),
    rating=8.7,
    director='Wachowski Sisters',
    runtime=136,
    poster_url='https://via.placeholder.com/150?text=The+Matrix'
)
movie1.genres.add(scifi, action)
movie1.cast.add(actor3)

movie2 = Movie.objects.create(
    title='Inception',
    description='A thief who steals corporate secrets through dream-sharing technology.',
    release_date=date(2010, 7, 16),
    rating=8.8,
    director='Christopher Nolan',
    runtime=148,
    poster_url='https://via.placeholder.com/150?text=Inception'
)
movie2.genres.add(scifi, thriller)
movie2.cast.add(actor2, actor4)

movie3 = Movie.objects.create(
    title='Top Gun: Maverick',
    description='After 30 years, Maverick is back to train new fighter pilots.',
    release_date=date(2022, 5, 27),
    rating=8.3,
    director='Joseph Kosinski',
    runtime=131,
    poster_url='https://via.placeholder.com/150?text=Top+Gun'
)
movie3.genres.add(action)
movie3.cast.add(actor1)

movie4 = Movie.objects.create(
    title='Interstellar',
    description='A team of explorers travel through a wormhole in space.',
    release_date=date(2014, 11, 7),
    rating=8.6,
    director='Christopher Nolan',
    runtime=169,
    poster_url='https://via.placeholder.com/150?text=Interstellar'
)
movie4.genres.add(scifi, drama)
movie4.cast.add(actor2)

movie5 = Movie.objects.create(
    title='The Dark Knight',
    description='Batman faces a new criminal mastermind known as the Joker.',
    release_date=date(2008, 7, 18),
    rating=9.0,
    director='Christopher Nolan',
    runtime=152,
    poster_url='https://via.placeholder.com/150?text=Dark+Knight'
)
movie5.genres.add(action, thriller, drama)

movie6 = Movie.objects.create(
    title='Avengers: Endgame',
    description='The remaining Avengers attempt to reverse Thanos\' actions.',
    release_date=date(2019, 4, 26),
    rating=8.4,
    director='Anthony Russo, Joe Russo',
    runtime=181,
    poster_url='https://via.placeholder.com/150?text=Avengers'
)
movie6.genres.add(action, scifi)
movie6.cast.add(actor4)

print("✓ Created 6 movies")
print("✓ Created 5 actors")
print("✓ Created 4 genres")
print("\nSample data loaded successfully!")
print("\nMovies in database:")
for movie in Movie.objects.all():
    print(f"- {movie.title} ({movie.rating}/10)")
