from flask import Flask, jsonify, request

app = Flask(__name__)

# Repositorio tempora de datos
# Esto no representa persistencia de datos
libros = {
    101: {
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible": True},
    102: {
        "id": 102, "titulo": "Python Crash C", "autor": "Eric Matthes", "disponible": True},
    103: {
        "id": 103, "titulo": "Architecture Patterns", "autor": "GoF", "disponible": False}
}

if __name__ == "__main__":
    app.run(debug=True, port=5002)

@app.get("/")
def inicio ():
    return jsonify(

{"mensaje": "API REST de Biblioteca Universitaria",
 "version": "1.0",
 "endpoints": [
     "Get /libros", 
     "GET /libros/<id>",
     "POST /libros",
     "PUT /libros/<id>",
    "DELETE /libros/<id>"
        ]
     }
)

    if __name__=="__main__":
        app.run(debug=True)
