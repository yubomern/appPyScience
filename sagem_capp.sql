-- users
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password TEXT NOT NULL
);

-- projects (kanban board)
CREATE TABLE projects (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    user_id INT REFERENCES users(id)
);

-- tasks (kanban columns)
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    status VARCHAR(50), -- TODO, DOING, DONE
    project_id INT REFERENCES projects(id)
);

-- products
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    prod_name VARCHAR(255),
    ref VARCHAR(100),
    sn VARCHAR(100),
    prod_image TEXT,
    prod_type VARCHAR(10) CHECK (prod_type IN ('BBS','AVS'))
);