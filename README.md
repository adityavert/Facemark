# FaceMark

**FaceMark** is a smart attendance management system built with Python and Streamlit. It provides separate portals for teachers and students and aims to make classroom attendance easier to manage using facial recognition, voice-based attendance, and student enrollment.

## Features

- **Student and Teacher Portals** – Separate interfaces for students and teachers.
- **Subject Management** – Teachers can create and manage subjects.
- **Student Enrollment** – Students can join subjects using a shared enrollment code.
- **QR Code Enrollment** – Students can access the enrollment flow through a QR code.
- **Face Recognition** – Supports face-based attendance workflows.
- **Voice Attendance** – Includes voice-based attendance processing.
- **Attendance Tracking** – Provides attendance-related information through the application.
- **Database Integration** – Uses Supabase for backend data storage.
- **Authentication** – Includes password hashing and verification.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web application interface |
| Supabase | Database and backend services |
| NumPy | Numerical operations |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| dlib | Facial feature processing |
| face_recognition_models | Face recognition model resources |
| Librosa | Audio processing |
| Resemblyzer | Voice embeddings |
| Segno | QR code generation |
| bcrypt | Password hashing |

## Project Structure

```text
Facemark/
│
├── app.py
├── requirements.txt
├── .streamlit/
├── .devcontainer/
├── assets/
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    └── screen/
```

The `src` directory contains the application's screens, components, database operations, and processing pipelines.

## Getting Started

### Prerequisites

- Python 3.10 or a compatible version
- Git
- A Supabase project
- Webcam and microphone for relevant attendance workflows

### 1. Clone the repository

```bash
git clone https://github.com/adityavert/Facemark.git
```

```bash
cd Facemark
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Some facial recognition dependencies may require additional system libraries or build tools.

### 4. Configure Supabase

Create a Supabase project and configure the database connection used by the application.

Add your Supabase credentials to the appropriate configuration file or environment variables expected by the database module.

Do not commit credentials or secret keys to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Streamlit will provide a local URL where you can open FaceMark in your browser.

## How It Works

1. Open FaceMark.
2. Select the appropriate student or teacher portal.
3. Teachers can access their subject management workflow.
4. Students can enroll in subjects using the enrollment flow.
5. Attendance workflows can use facial or voice-based processing.
6. Attendance-related information can be accessed through the application.

## Use Cases

- Classroom attendance management
- Student enrollment and subject organization
- Exploring face recognition for attendance
- Exploring voice-based attendance systems
- Reducing manual attendance work

## Future Improvements

- Improve recognition accuracy under different lighting and environmental conditions.
- Add stronger attendance verification to prevent proxy attendance.
- Provide detailed attendance analytics and downloadable reports.
- Improve error handling and recognition feedback.
- Add role-based access controls and stronger session management.
- Improve mobile responsiveness.

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Open a pull request.

## License

A license has not yet been specified in this repository. Please contact the repository owner before redistributing or using the project commercially.

## Author

**Aditya Raj**

GitHub: [@adityavert](https://github.com/adityavert)

Project Repository: [FaceMark](https://github.com/adityavert/Facemark)
