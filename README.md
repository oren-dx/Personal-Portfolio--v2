# Personal-Portfolio--v2

# 👨‍💻 Django Personal Portfolio Website

A modern and responsive **Personal Portfolio Web Application** built with **Python and Django**. This project is designed to showcase personal information, skills, projects, education, professional experience, and provide a contact system for visitors.

## 🚀 Features

### 👤 Profile Management

- Personal profile information
- Professional title
- Profile picture
- Email and phone number
- Location
- Professional bio
- GitHub profile link
- LinkedIn profile link
- Personal website link

### 💻 Skills Management

- Add and manage technical skills
- Skill proficiency percentage
- Dynamic skill display
- Manage skills through Django Admin

### 📂 Project Management

- Add portfolio projects
- Project title and description
- Technologies used
- Project images
- Live project URL
- GitHub repository URL
- Project creation date

### 💼 Experience Management

- Job/experience title
- Company name
- Location
- Start date
- End date
- Experience description
- Student and professional experience support

### 🎓 Education Management

- Degree/program name
- Institution name
- Location
- Start date
- End date
- Education description

### 📧 Contact System

Visitors can:

- Submit their name
- Provide email address
- Add a subject
- Send messages
- Contact the portfolio owner directly

The admin can manage contact messages through the Django Admin panel.

## 🛠️ Technologies Used

- **Python**
- **Django**
- **SQLite**
- **HTML5**
- **CSS3**
- **Bootstrap**
- **JavaScript**
- **Pillow**

## 📂 Main Models

The project contains the following Django models:

| Model | Purpose |
|---|---|
| `Profile` | Personal and professional information |
| `Skill` | Technical and professional skills |
| `Project` | Portfolio project information |
| `Experience` | Work and student experience |
| `Education` | Educational background |
| `ContactMessage` | Visitor contact messages |

## 📊 Project Relationship

```text
Profile
   │
   ├── Skills
   │
   ├── Projects
   │
   ├── Experience
   │
   ├── Education
   │
   └── ContactMessage

This project is developed for educational and portfolio purposes.
