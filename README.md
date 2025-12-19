# Portfolio Website - FLIPR Placement Task

A full-stack portfolio application with landing page and admin panel for managing projects, clients, contacts, and newsletter subscriptions.

## Tech Stack

**Frontend:**
- HTML5
- CSS3
- Vanilla JavaScript

**Backend:**
- Python 3
- Flask
- Flask-PyMongo
- Flask-CORS

**Database:**
- MongoDB Atlas

## Features

### Landing Page
- Hero section with gradient design
- Projects section displaying all projects with images
- Happy Clients section with testimonials and circular images
- Contact form to submit inquiries
- Newsletter subscription form
- Responsive mobile-friendly design

### Admin Panel
- Project management (add/view/delete projects)
- Client management (add/view/delete clients)
- Contact submissions viewer
- Newsletter subscribers list
- Image URL preview functionality
- Tab-based navigation

## Project Structure

```
portfolio-project/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .env
│   └── venv/
│
└── frontend/
    ├── index.html (Landing page)
    └── admin.html (Admin panel)
```

## Installation

### Backend Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create .env file:
```
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/portfolio
PORT=5000
```

4. Run backend:
```bash
python app.py
```

Backend runs at: `http://localhost:5000`

### Frontend Setup

1. Create frontend folder
2. Save index.html and admin.html
3. Open in browser or serve with local server

## API Endpoints

```
GET    /api/projects           - Get all projects
POST   /api/projects           - Add new project
DELETE /api/projects/<id>      - Delete project

GET    /api/clients            - Get all clients
POST   /api/clients            - Add new client
DELETE /api/clients/<id>       - Delete client

GET    /api/contacts           - Get all contact submissions
POST   /api/contacts           - Submit contact form
DELETE /api/contacts/<id>      - Delete contact

GET    /api/newsletters        - Get all subscribers
POST   /api/newsletters        - Subscribe to newsletter
DELETE /api/newsletters/<id>   - Unsubscribe
```

## How to Use

### Adding Projects
1. Open admin.html
2. Go to Projects tab
3. Fill in: Name, Description, Image URL
4. Click "Add Project"
5. Project appears on landing page instantly

### Adding Clients
1. Open admin.html
2. Click Clients tab
3. Fill in: Name, Designation, Testimonial, Image URL
4. Click "Add Client"
5. Client appears in "Happy Clients" section on landing page

### Viewing Submissions
1. Open admin.html
2. Click "Contacts" tab to see contact form submissions
3. Click "Newsletters" tab to see email subscriptions

## Image URLs

Use these working image URLs for testing:

**Projects:**
```
https://picsum.photos/300/200?random=1
https://picsum.photos/300/200?random=2
https://picsum.photos/300/200?random=3
https://picsum.photos/300/200?random=4
```

**Clients:**
```
https://picsum.photos/120/120?random=5
https://picsum.photos/120/120?random=6
https://picsum.photos/120/120?random=7
https://picsum.photos/120/120?random=8
```

Or use Unsplash images:
```
https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=500&h=300&fit=crop
https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=120&h=120&fit=crop
```

## Database Setup

1. Create free MongoDB Atlas account at https://www.mongodb.com/cloud/atlas
2. Create a cluster
3. Create database user (username: admin, set password)
4. Get connection string
5. Replace in .env file
6. Whitelist your IP in Network Access

## Deployment

### Backend
- Deploy to Heroku, Railway, or Render
- Set environment variables in deployment platform
- Update API_URL in frontend to production backend

### Frontend
- Deploy to Vercel or Netlify
- Update API_URL constant to production backend URL

## Requirements

- Python 3.7+
- MongoDB Atlas account (free tier)
- Modern web browser
- Internet connection

## File Descriptions

- **app.py** - Main Flask application with all API routes
- **index.html** - Landing page with projects, clients, contact form
- **admin.html** - Admin panel for managing content
- **requirements.txt** - Python dependencies list
- **.env** - Environment variables (MongoDB URI, PORT)

## Testing

1. Backend health check:
```bash
curl http://localhost:5000/api/health
```

2. Add project in admin panel
3. Verify it appears on landing page
4. Test contact form
5. Test newsletter subscription

## Common Issues

**MongoDB not connected:**
- Check .env file has correct MONGO_URI
- Verify IP is whitelisted in MongoDB Atlas
- Ensure database user has correct password

**API not responding:**
- Ensure Flask is running on port 5000
- Check browser console for CORS errors
- Verify API_URL is correct in HTML files

**Images not loading:**
- Use https:// URLs (not http://)
- Use full URLs from CDNs
- Try Picsum URLs if others fail

## Features Implemented

 Landing page with responsive design
 Projects section with database integration
 Clients testimonials section
 Contact form with backend storage
 Newsletter subscription
 Admin panel for content management
 MongoDB database integration
 REST API backend
 CORS enabled for frontend communication
 Error handling and validation

## Future Improvements

- Image cropping functionality
- Admin authentication
- Email notifications
- Advanced search and filtering
- Analytics dashboard
- User roles and permissions
- Content export to CSV

## License

Open source - use freely for learning and projects
