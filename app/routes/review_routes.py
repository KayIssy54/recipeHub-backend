from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.review import Review
from app.models.recipe import Recipe


review_bp = Blueprint(
    "reviews",
    __name__
)


# Get reviews for a recipe
@review_bp.get("/recipe/<int:recipe_id>")
def get_reviews(recipe_id):

    reviews = Review.query.filter_by(
        recipe_id=recipe_id
    ).all()


    return jsonify([
        {
            "review_id": review.review_id,
            "rating": review.rating,
            "comment": review.comment,
            "created_at": review.created_at,
            "user": {
                "user_id": review.user.user_id,
                "first_name": review.user.first_name,
                "last_name": review.user.last_name
            }
        }
        for review in reviews
    ]), 200

# Get my reviews
@review_bp.get("/my")
@jwt_required()
def get_my_reviews():

    user_id = int(get_jwt_identity())

    reviews = Review.query.filter_by(
        user_id=user_id
    ).all()

    return jsonify([
        {
            "review_id": review.review_id,
            "recipe_id": review.recipe_id,
            "rating": review.rating,
            "comment": review.comment,
            "created_at": review.created_at,
            "recipe": {
                "title": review.recipe.title
            }
        }
        for review in reviews
    ]), 200

# Add review
@review_bp.post("/<int:recipe_id>")
@jwt_required()
def add_review(recipe_id):

    user_id = int(get_jwt_identity())


    data = request.get_json()


    review = Review(
        user_id=user_id,
        recipe_id=recipe_id,
        rating=data["rating"],
        comment=data["comment"]
    )


    db.session.add(review)
    db.session.commit()


    return jsonify({
        "message": "Review added successfully"
    }), 201



# Delete review
@review_bp.delete("/<int:review_id>")
@jwt_required()
def delete_review(review_id):

    user_id = int(get_jwt_identity())


    review = Review.query.filter_by(
        review_id=review_id,
        user_id=user_id
    ).first()


    if not review:
        return jsonify({
            "error": "Review not found"
        }), 404


    db.session.delete(review)
    db.session.commit()


    return jsonify({
        "message": "Review deleted"
    }), 200