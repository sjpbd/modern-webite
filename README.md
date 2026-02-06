# St. Joseph Province, Bangladesh - Full Stack Website

A modern, professional, and responsive website for St. Joseph Province, Bangladesh - the Holy Cross Brothers congregation.

## Project Structure

```
/mnt/okcomputer/output/
├── stjoseph-backend/     # Django REST API Backend
├── stjoseph-frontend/    # Vue.js 3 Frontend
└── Design.md             # Design PRD Document
```

## Features

### Public Pages
- **Home Page**: Hero slider with animations, About section, Ministry map, Latest news with horizontal scroll, FAQ section
- **About Us**: Mission & vision, Provincial message, Administration team, History timeline
- **Ministries**: Education, Rehabilitation, Formation, Social Work with interactive Bangladesh map
- **Members Directory**: Searchable member list with A-Z filter with names and images
- **Obituary**: Memorial page for departed brothers - image and names of each Brother
- **Resources**: Newsnotes, Projects, Constitutions (with PDF attachment support)
- **Contact**: Fully functional contact form

## Technology Stack

### Backend
- **Django 5.0+**: Python web framework
- **Django REST Framework**: API development
- **Django CORS Headers**: Cross-origin resource sharing
- **SQLite**: Database (can be upgraded to PostgreSQL)

### Frontend
- **Vue.js 3**: Progressive JavaScript framework
- **Vue Router**: Client-side routing
- **Pinia**: State management
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client
- **Vite**: Build tool

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd stjoseph-backend
```

2. Install Python dependencies:
```bash
pip install django djangorestframework django-cors-headers pillow
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Create sample data (optional):
```bash
python create_sample_data.py
```

5. Create a superuser:
```bash
python manage.py createsuperuser
```

6. Start the development server:
```bash
python manage.py runserver
```

The backend API will be available at `http://localhost:8000/api/`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd stjoseph-frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173/`

## API Endpoints

- `GET /api/team/` - Administration team members
- `GET /api/brothers/` - Brothers directory
- `GET /api/brothers/by_letter/` - Brothers grouped by first letter
- `GET /api/obituaries/` - Obituaries
- `GET /api/ministries/` - Ministries list
- `GET /api/news/` - News articles
- `GET /api/resources/` - Resources with PDFs
- `POST /api/contact/` - Contact form submission
- `GET /api/faqs/` - Frequently asked questions
- `GET /api/quotes/` - Words of wisdom quotes
- `GET /api/hero-slides/` - Hero slider content
- `GET /api/history/` - History timeline events
- `GET /api/stats/` - Dashboard statistics

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/`

Default credentials (if using sample data):
- Username: `admin`
- Password: `admin123`

## Design

The website follows a "Sacred Kineticism" design philosophy with:
- Gold (#d1b000) as the primary color
- Lora serif font for headings
- Roboto sans-serif for body text
- Smooth animations and transitions
- Responsive design for all devices

See `Design.md` for detailed design specifications.

## Project Statistics

- **130+ Brothers** serving in Bangladesh
- **22 Schools & Colleges**
- **10 Hostels**
- **25+ Years** as a Province

## License

This project is proprietary and belongs to St. Joseph Province, Bangladesh.

## Contact

For questions or support, please contact:
- Email: info@stjosephprovince.org
- Address: 97 Asad Avenue, Mohammadpur, Dhaka-1207, Bangladesh
