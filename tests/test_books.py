def test_create_book(client, book_data):
    response = client.post("/books", json=book_data)
    assert response.status_code == 201
    assert response.json()["title"] == "Abacate"
    assert response.json()["id"] is not None


def test_get_books(client):
    response = client.get("/books")
    assert response.status_code == 200


def test_get_book_not_found(client):
    response = client.get("/books/9999")
    assert response.status_code == 404


def test_create_duplicate_isbn(client, book_data):
    client.post("/books", json=book_data)
    response = client.post("/books", json=book_data)
    assert response.status_code == 400


def test_delete_book(client, book_data):
    create = client.post("/books", json=book_data)
    book_id = create.json()["id"]
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 204
