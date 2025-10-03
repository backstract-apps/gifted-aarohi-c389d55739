from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_persons(db: Session):

    query = db.query(models.Persons)

    persons_all = query.all()
    persons_all = (
        [new_data.to_dict() for new_data in persons_all] if persons_all else persons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_all": persons_all},
    }
    return res


async def get_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    persons_one = query.first()

    persons_one = (
        (
            persons_one.to_dict()
            if hasattr(persons_one, "to_dict")
            else vars(persons_one)
        )
        if persons_one
        else persons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_one": persons_one},
    }
    return res


async def post_persons(db: Session, raw_data: schemas.PostPersons):
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student

    record_to_be_added = {"age": age, "name": name, "is_student": is_student}
    new_persons = models.Persons(**record_to_be_added)
    db.add(new_persons)
    db.commit()
    db.refresh(new_persons)
    persons_inserted_record = new_persons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_inserted_record": persons_inserted_record},
    }
    return res


async def put_persons_id(db: Session, raw_data: schemas.PutPersonsId):
    id: int = raw_data.id
    name: str = raw_data.name
    age: int = raw_data.age
    is_student: int = raw_data.is_student

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))
    persons_edited_record = query.first()

    if persons_edited_record:
        for key, value in {
            "id": id,
            "age": age,
            "name": name,
            "is_student": is_student,
        }.items():
            setattr(persons_edited_record, key, value)

        db.commit()
        db.refresh(persons_edited_record)

        persons_edited_record = (
            persons_edited_record.to_dict()
            if hasattr(persons_edited_record, "to_dict")
            else vars(persons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_edited_record": persons_edited_record},
    }
    return res


async def delete_persons_id(db: Session, id: int):

    query = db.query(models.Persons)
    query = query.filter(and_(models.Persons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        persons_deleted = record_to_delete.to_dict()
    else:
        persons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"persons_deleted": persons_deleted},
    }
    return res
