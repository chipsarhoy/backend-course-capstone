# README

## Disney Parks Management

This management system is to keep track of the many moving pieces that comprise Disney's parks and operations. (Coming from an existing Cast Member).

## Tables

- Parks
- Users
- Cast Members
- Lands
- Attractions
- Characters
- Auth

## Roles

- General Manager (general-manager)
- Land Manager (land-manager)
- Manager (manager)
- Lead (lead)
- Cast Member (cast-member)

## Permissions

**Minimum role required to peform specific operations**

### Users

- Create (Anyone)
- Get (Lead)
- Update (Manager or Self User)
- Delete (Manager)

### Cast Members

- Create (Manager)
- Get (Cast Member)
- Update (Manager or Self User)
- Delete (Manager)

### Parks

- Create (General Manager)
- Get (Any Authenticated User)
- Update (General Manager)
- Delete (General Manager)
- Assigning Cast Member to Park (Land Manager)

### Lands

- Create (Land Manager)
- Add Character to Land (Land Manager)
- Get (Any Authenticated User)
- Update (Land Manager)
- Delete (General Manager)

### Attractions

- Create (Land Manager)
- Get (Any Authenticated User)
- Update (Lead)
- Delete (Land Manager)

### Characters

- Create (Manager)
- Toggle Character to Break (Lead)
- Get (Any Authenticated User)
- Update (Manager)
- Delete (Land Manager)

## What I've Learned this Semester

I learned how to create, manage, and organize a functioning backend server by designing models, schemas, and controllers. I learned how to implement decorators that can be reused as necessary with every function. I also learned a method of implementing authentication and authorization to ensure the security layer of my application protects the data. Finally, I learned the native syntax to SQLAlchemy, which is very beneficial to me in the long run as I should be able to leverage throughout my career in the future.

## My Favorite Part of Class

I really appreciate Sarah and Leo as instructors because of how well they answer the questions that I really needed to ask. When a certain concept or tool needed more clarification, their explanations helped solidify the information. My favorite part was being able to have these conversations with the instructors so that I can best understand the curriculum.
