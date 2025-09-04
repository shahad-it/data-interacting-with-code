# pylint: disable=missing-docstring, C0103

def directors_count(db):
    # return the number of directors contained in the database
    query = "SELECT COUNT(*) FROM directors;"
    db.execute(query)
    result = db.fetchone()[0]
    return result


def directors_list(db):
    # return the list of all the directors sorted in alphabetical order
    query = "SELECT name FROM directors ORDER BY name ASC;"
    db.execute(query)
    results = [row[0] for row in db.fetchall()]
    return results


def river_movies(db):
    # return the list of all movies which contain the word "River"
    # in their title as a standalone word, sorted in alphabetical order
    query = """
        SELECT title
        FROM movies
        WHERE
            title = 'River'
            OR title LIKE 'River %'
            OR title LIKE '% River'
            OR title LIKE '% River %'
        ORDER BY title ASC;
    """
    db.execute(query)
    results = [row[0] for row in db.fetchall()]
    return results


def directors_named_like_count(db, name):
    # return the number of directors which contain a given word in their name
    query = "SELECT COUNT(*) FROM directors WHERE name LIKE ?;"
    param = f"%{name}%"
    db.execute(query, (param,))
    result = db.fetchone()[0]
    return result


def movies_longer_than(db, min_length):
    # return this list of all movies which are longer than a given duration,
    # sorted in the alphabetical order
    query = "SELECT title FROM movies WHERE minutes > ? ORDER BY title ASC;"
    db.execute(query, (min_length,))
    results = [row[0] for row in db.fetchall()]
    return results
