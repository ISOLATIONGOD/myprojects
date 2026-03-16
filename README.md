## FastAPI Image Feed API

This repository contains a lightweight **FastAPI** backend designed for handling file uploads and serving a chronological post feed. It utilizes **SQLAlchemy** for asynchronous database interactions and integrates with **ImageKit** for image management.

---

### 🚀 Features

* **Asynchronous Database Operations**: Built with `SQLAlchemy` and `AsyncSession` for high-performance data handling.
* **Automatic Table Creation**: Uses a FastAPI `lifespan` context manager to initialize database tables on startup.
* **File Upload Support**: Accepts `multipart/form-data` for handling file uploads alongside text metadata.
* **Post Feed**: A dedicated GET endpoint to retrieve all posts, sorted by the most recent first.
* **Cloud Integration**: Ready for ImageKit integration (based on imports).

---

### 🛠️ Tech Stack

* **Framework**: FastAPI
* **ORM**: SQLAlchemy (Async)
* **Database**: (Defined in `app.db`)
* **Image Hosting**: ImageKit.io

---

### 📁 API Endpoints

#### 1. Upload a Post

`POST /upload`
Allows users to upload a file with a caption. Currently, it stores a reference in the database with placeholder metadata.

* **Form Data**:
* `file`: The image/file to upload.
* `caption`: A string describing the post.



#### 2. Get Feed

`GET /feed`
Fetches a list of all posts stored in the database.

* **Response**: A JSON object containing an array of posts, including `id`, `caption`, `url`, and `created_at` (ISO format).

---

### 💻 Getting Started

1. **Install Dependencies**:
```bash
pip install fastapi sqlalchemy imagekitio uvicorn

```


2. **Run the Application**:
```bash
uvicorn app:app --reload

```


3. **Access Documentation**:
Once running, navigate to `http://127.0.0.1:8000/docs` to test the endpoints via the interactive Swagger UI.

---

### 📝 Note on Current Implementation

The current `upload_file` logic uses "dummy" values for the URL and filename. To make this production-ready, you'll need to link the `imagekit` upload logic to generate real URLs before committing to the database.

**Would you like me to write the actual ImageKit upload logic to replace those dummy URLs in your `upload_file` function?**
