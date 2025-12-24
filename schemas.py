from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    current_weight: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    current_weight: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Goals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_calories: Optional[int]=None
    target_macros: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGoals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_calories: Optional[int]=None
    target_macros: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Foods(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None


class ReadFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    ingredients_text: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    ingredients_text: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None
    class Config:
        from_attributes = True


class MealEntries(BaseModel):
    user_id: Optional[int]=None
    meal_type: Optional[str]=None
    log_datetime_dt: Optional[Any]=None
    food_name: Optional[str]=None
    calories_consumed: Optional[int]=None


class ReadMealEntries(BaseModel):
    user_id: Optional[int]=None
    meal_type: Optional[str]=None
    log_datetime_dt: Optional[Any]=None
    food_name: Optional[str]=None
    calories_consumed: Optional[int]=None
    class Config:
        from_attributes = True




class PostGoals(BaseModel):
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_calories: Optional[int]=None
    target_macros: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    ingredients_text: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None

    class Config:
        from_attributes = True



class PostFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMealEntries(BaseModel):
    user_id: Optional[int]=None
    meal_type: Optional[str]=None
    log_datetime_dt: Optional[str]=None
    food_name: Optional[str]=None
    calories_consumed: Optional[int]=None

    class Config:
        from_attributes = True



class PutMealEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    meal_type: Optional[str]=None
    log_datetime_dt: Optional[str]=None
    food_name: Optional[str]=None
    calories_consumed: Optional[int]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    ingredients_text: Optional[str]=None
    serving_count: Optional[int]=None
    total_calories: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    current_weight: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGoalsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    goal_type: Optional[str]=None
    target_calories: Optional[int]=None
    target_macros: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    current_weight: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodsIdQueryParams(BaseModel):
    """Query parameter validation for get_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
