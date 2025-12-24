from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_meal_entries_id(db: Session, id: int):

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))

    meal_entries_one = query.first()

    meal_entries_one = (
        (
            meal_entries_one.to_dict()
            if hasattr(meal_entries_one, "to_dict")
            else vars(meal_entries_one)
        )
        if meal_entries_one
        else meal_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_one": meal_entries_one},
    }
    return res


async def get_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    goals_one = query.first()

    goals_one = (
        (goals_one.to_dict() if hasattr(goals_one, "to_dict") else vars(goals_one))
        if goals_one
        else goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_one": goals_one},
    }
    return res


async def post_goals(db: Session, raw_data: schemas.PostGoals):
    user_id: int = raw_data.user_id
    goal_type: str = raw_data.goal_type
    target_calories: int = raw_data.target_calories
    target_macros: str = raw_data.target_macros
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "goal_type": goal_type,
        "created_at_dt": created_at_dt,
        "target_macros": target_macros,
        "target_calories": target_calories,
    }
    new_goals = models.Goals(**record_to_be_added)
    db.add(new_goals)
    db.commit()
    # db.refresh(new_goals)
    goals_inserted_record = new_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_inserted_record": goals_inserted_record},
    }
    return res


async def get_foods(db: Session):

    query = db.query(models.Foods)

    foods_all = query.all()
    foods_all = (
        [new_data.to_dict() for new_data in foods_all] if foods_all else foods_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_all": foods_all},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    ingredients_text: str = raw_data.ingredients_text
    serving_count: int = raw_data.serving_count
    total_calories: int = raw_data.total_calories

    record_to_be_added = {
        "title": title,
        "user_id": user_id,
        "serving_count": serving_count,
        "total_calories": total_calories,
        "ingredients_text": ingredients_text,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_meal_entries(db: Session):

    query = db.query(models.MealEntries)

    meal_entries_all = query.all()
    meal_entries_all = (
        [new_data.to_dict() for new_data in meal_entries_all]
        if meal_entries_all
        else meal_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_all": meal_entries_all},
    }
    return res


async def post_foods(db: Session, raw_data: schemas.PostFoods):
    name: str = raw_data.name
    calories: int = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "carbs_g": carbs_g,
        "calories": calories,
        "protein_g": protein_g,
    }
    new_foods = models.Foods(**record_to_be_added)
    db.add(new_foods)
    db.commit()
    # db.refresh(new_foods)
    foods_inserted_record = new_foods.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_inserted_record": foods_inserted_record},
    }
    return res


async def put_foods_id(db: Session, raw_data: schemas.PutFoodsId):
    id: int = raw_data.id
    name: str = raw_data.name
    calories: int = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))
    foods_edited_record = query.first()

    if foods_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "carbs_g": carbs_g,
            "calories": calories,
            "protein_g": protein_g,
        }.items():
            setattr(foods_edited_record, key, value)

        db.commit()

        # db.refresh(foods_edited_record)

        foods_edited_record = (
            foods_edited_record.to_dict()
            if hasattr(foods_edited_record, "to_dict")
            else vars(foods_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_edited_record": foods_edited_record},
    }
    return res


async def delete_foods_id(db: Session, id: int):

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        foods_deleted = record_to_delete.to_dict()
    else:
        foods_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_deleted": foods_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_meal_entries(db: Session, raw_data: schemas.PostMealEntries):
    user_id: int = raw_data.user_id
    meal_type: str = raw_data.meal_type
    log_datetime_dt: str = convert_to_datetime(raw_data.log_datetime_dt)
    food_name: str = raw_data.food_name
    calories_consumed: int = raw_data.calories_consumed

    record_to_be_added = {
        "user_id": user_id,
        "food_name": food_name,
        "meal_type": meal_type,
        "log_datetime_dt": log_datetime_dt,
        "calories_consumed": calories_consumed,
    }
    new_meal_entries = models.MealEntries(**record_to_be_added)
    db.add(new_meal_entries)
    db.commit()
    # db.refresh(new_meal_entries)
    meal_entries_inserted_record = new_meal_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_inserted_record": meal_entries_inserted_record},
    }
    return res


async def put_meal_entries_id(db: Session, raw_data: schemas.PutMealEntriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    meal_type: str = raw_data.meal_type
    log_datetime_dt: str = convert_to_datetime(raw_data.log_datetime_dt)
    food_name: str = raw_data.food_name
    calories_consumed: int = raw_data.calories_consumed

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))
    meal_entries_edited_record = query.first()

    if meal_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "food_name": food_name,
            "meal_type": meal_type,
            "log_datetime_dt": log_datetime_dt,
            "calories_consumed": calories_consumed,
        }.items():
            setattr(meal_entries_edited_record, key, value)

        db.commit()

        # db.refresh(meal_entries_edited_record)

        meal_entries_edited_record = (
            meal_entries_edited_record.to_dict()
            if hasattr(meal_entries_edited_record, "to_dict")
            else vars(meal_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_edited_record": meal_entries_edited_record},
    }
    return res


async def delete_meal_entries_id(db: Session, id: int):

    query = db.query(models.MealEntries)
    query = query.filter(and_(models.MealEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_entries_deleted = record_to_delete.to_dict()
    else:
        meal_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_entries_deleted": meal_entries_deleted},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    title: str = raw_data.title
    ingredients_text: str = raw_data.ingredients_text
    serving_count: int = raw_data.serving_count
    total_calories: int = raw_data.total_calories

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "serving_count": serving_count,
            "total_calories": total_calories,
            "ingredients_text": ingredients_text,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_goals(db: Session):

    query = db.query(models.Goals)

    goals_all = query.all()
    goals_all = (
        [new_data.to_dict() for new_data in goals_all] if goals_all else goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_all": goals_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    current_weight: float = raw_data.current_weight
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "current_weight": current_weight,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def put_goals_id(db: Session, raw_data: schemas.PutGoalsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    goal_type: str = raw_data.goal_type
    target_calories: int = raw_data.target_calories
    target_macros: str = raw_data.target_macros
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))
    goals_edited_record = query.first()

    if goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "goal_type": goal_type,
            "created_at_dt": created_at_dt,
            "target_macros": target_macros,
            "target_calories": target_calories,
        }.items():
            setattr(goals_edited_record, key, value)

        db.commit()

        # db.refresh(goals_edited_record)

        goals_edited_record = (
            goals_edited_record.to_dict()
            if hasattr(goals_edited_record, "to_dict")
            else vars(goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_edited_record": goals_edited_record},
    }
    return res


async def delete_goals_id(db: Session, id: int):

    query = db.query(models.Goals)
    query = query.filter(and_(models.Goals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        goals_deleted = record_to_delete.to_dict()
    else:
        goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"goals_deleted": goals_deleted},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_foods_id(db: Session, id: int):

    query = db.query(models.Foods)
    query = query.filter(and_(models.Foods.id == id))

    foods_one = query.first()

    foods_one = (
        (foods_one.to_dict() if hasattr(foods_one, "to_dict") else vars(foods_one))
        if foods_one
        else foods_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"foods_one": foods_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    current_weight: float = raw_data.current_weight
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "current_weight": current_weight,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
