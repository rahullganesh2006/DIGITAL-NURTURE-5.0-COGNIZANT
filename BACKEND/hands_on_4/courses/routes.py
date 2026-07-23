from flask import Blueprint, jsonify, request

courses_bp = Blueprint(
    "courses",
    __name__,
    url_prefix="/api/courses"
)

courses = [
    {
        "id": 1,
        "name": "Database Management",
        "code": "DBMS101",
        "credits": 4
    }
]


@courses_bp.route("/", methods=["GET"])
def get_courses():
    return jsonify(courses)


@courses_bp.route("/", methods=["POST"])
def create_course():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "JSON body required"
        }), 400

    required = ["name", "code", "credits"]

    for field in required:
        if field not in data:
            return jsonify({
                "status": "error",
                "message": f"{field} is required"
            }), 400

    new_course = {
        "id": len(courses) + 1,
        "name": data["name"],
        "code": data["code"],
        "credits": data["credits"]
    }

    courses.append(new_course)

    return jsonify(new_course), 201


@courses_bp.route("/<int:course_id>/", methods=["GET"])
def get_course(course_id):

    for course in courses:
        if course["id"] == course_id:
            return jsonify(course)

    return jsonify({
        "status": "error",
        "message": "Course not found"
    }), 404


@courses_bp.route("/<int:course_id>/", methods=["PUT"])
def update_course(course_id):

    data = request.get_json()

    for course in courses:

        if course["id"] == course_id:

            course["name"] = data.get("name", course["name"])
            course["code"] = data.get("code", course["code"])
            course["credits"] = data.get("credits", course["credits"])

            return jsonify(course)

    return jsonify({
        "status": "error",
        "message": "Course not found"
    }), 404


@courses_bp.route("/<int:course_id>/", methods=["DELETE"])
def delete_course(course_id):

    for course in courses:

        if course["id"] == course_id:

            courses.remove(course)

            return jsonify({
                "status": "success",
                "message": "Course deleted"
            })

    return jsonify({
        "status": "error",
        "message": "Course not found"
    }), 404