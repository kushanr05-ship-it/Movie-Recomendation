from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime

def add_heading_with_color(doc, text, level, color=None):
    """Add a heading with optional color"""
    heading = doc.add_heading(text, level=level)
    if color:
        for run in heading.runs:
            run.font.color.rgb = color

def set_cell_background(cell, fill):
    """Set cell background color"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), fill)
    cell._element.get_or_add_tcPr().append(shading_elm)

# Create document
doc = Document()

# Title Page
title = doc.add_heading('CINEVIEW', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.size = Pt(48)
    run.font.color.rgb = RGBColor(220, 20, 60)

subtitle = doc.add_paragraph('AI Movie Discovery Platform')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle_format = subtitle.runs[0]
subtitle_format.font.size = Pt(24)
subtitle_format.font.color.rgb = RGBColor(70, 130, 180)

doc.add_paragraph()
report_title = doc.add_paragraph('Comprehensive Technical & Implementation Report')
report_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in report_title.runs:
    run.font.size = Pt(16)
    run.font.bold = True

doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

date_para = doc.add_paragraph(f'Report Generated: {datetime.now().strftime("%B %d, %Y")}')
date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# Table of Contents
doc.add_heading('Table of Contents', 1)
contents = [
    '1. Introduction',
    '   1.1 Project Overview',
    '   1.2 Objectives and Goals',
    '   1.3 Key Features',
    '',
    '2. System Architecture & Design',
    '   2.1 Technology Stack',
    '   2.2 Architecture Overview',
    '   2.3 Component Breakdown',
    '   2.4 Database Design',
    '',
    '3. Installation & Setup Guide',
    '   3.1 System Requirements',
    '   3.2 Installation Steps',
    '   3.3 Configuration',
    '   3.4 Environment Variables',
    '',
    '4. API Documentation',
    '   4.1 API Overview',
    '   4.2 Authentication',
    '   4.3 Endpoints Reference',
    '   4.4 Request/Response Examples',
    '   4.5 Error Handling',
    '',
    '5. User Guide & Interface',
    '   5.1 Getting Started',
    '   5.2 Navigation Guide',
    '   5.3 Features Tutorial',
    '   5.4 Tips and Tricks',
    '',
    '6. Technical Implementation',
    '   6.1 Frontend Architecture',
    '   6.2 Backend Services',
    '   6.3 Integration with External APIs',
    '   6.4 Performance Optimization',
    '',
    '7. Deployment & Maintenance',
    '   7.1 Deployment Instructions',
    '   7.2 Monitoring and Logging',
    '   7.3 Troubleshooting',
    '   7.4 Maintenance Schedule',
]

for content in contents:
    if content.strip():
        if content.startswith('   '):
            doc.add_paragraph(content, style='List Bullet')
        else:
            doc.add_paragraph(content, style='List Number')
    else:
        doc.add_paragraph()

doc.add_page_break()

# Chapter 1: Introduction
add_heading_with_color(doc, '1. Introduction', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '1.1 Project Overview', 2)
doc.add_paragraph(
    'CINEVIEW is an innovative AI-powered movie discovery platform designed to revolutionize how users discover, '
    'explore, and manage their movie preferences. Built with cutting-edge technology, CINEVIEW combines artificial intelligence, '
    'real-time data aggregation, and intuitive user interface design to create a seamless entertainment discovery experience.'
)

doc.add_paragraph(
    'The platform integrates with The Movie Database (TMDB) API to provide comprehensive movie information, ratings, and recommendations. '
    'Users can search for movies, view detailed information, manage watchlists, and receive personalized recommendations based on their preferences and viewing history.'
)

add_heading_with_color(doc, '1.2 Objectives and Goals', 2)
objectives = [
    'Provide users with an intuitive interface for discovering movies across multiple genres and categories',
    'Deliver personalized movie recommendations using AI-powered algorithms',
    'Enable users to maintain personalized watchlists and track their viewing preferences',
    'Integrate multiple data sources to provide comprehensive and accurate movie information',
    'Ensure scalability and performance optimization for handling high user volumes',
    'Maintain data security and user privacy throughout the platform',
]
for obj in objectives:
    doc.add_paragraph(obj, style='List Bullet')

add_heading_with_color(doc, '1.3 Key Features', 2)
doc.add_paragraph('CINEVIEW offers a comprehensive suite of features:')
features = [
    'Trending Movies: Real-time display of trending movies updated daily',
    'Advanced Search: Full-text search with filtering and sorting options',
    'Genre-Based Discovery: Browse movies by genres including Sci-Fi, Action, Comedy, Horror, and more',
    'Detailed Movie Information: Comprehensive details including ratings, cast, synopsis, and reviews',
    'Personalized Watchlist: Users can create and manage their personalized watchlist',
    'User Profiles: Profile management with preference settings',
    'AI Recommendations: Smart recommendations based on user behavior and preferences',
    'Responsive Design: Optimized for desktop, tablet, and mobile devices',
]
for feature in features:
    doc.add_paragraph(feature, style='List Bullet')

doc.add_page_break()

# Chapter 2: System Architecture & Design
add_heading_with_color(doc, '2. System Architecture & Design', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '2.1 Technology Stack', 2)
doc.add_paragraph('CINEVIEW is built on a modern, scalable technology stack:')

# Create technology table
table = doc.add_table(rows=9, cols=2)
table.style = 'Light Grid Accent 1'
header_cells = table.rows[0].cells
header_cells[0].text = 'Component'
header_cells[1].text = 'Technology'

data = [
    ('Backend Framework', 'FastAPI (Python)'),
    ('Server', 'Uvicorn ASGI Server'),
    ('Frontend Framework', 'HTML5/CSS3/JavaScript'),
    ('Templating', 'Jinja2'),
    ('API Integration', 'HTTPX (Async HTTP Client)'),
    ('Data Validation', 'Pydantic'),
    ('External APIs', 'TMDB API, Gensara AI API'),
    ('Deployment', 'Vercel Cloud Platform'),
]

for i, (component, tech) in enumerate(data, 1):
    cells = table.rows[i].cells
    cells[0].text = component
    cells[1].text = tech

doc.add_paragraph()

add_heading_with_color(doc, '2.2 Architecture Overview', 2)
doc.add_paragraph(
    'CINEVIEW follows a modern three-tier architecture pattern:'
)

arch_points = [
    'Presentation Layer: HTML/CSS/JavaScript frontend with responsive design',
    'Application Layer: FastAPI backend handling business logic and API routing',
    'Data Integration Layer: External APIs (TMDB, Gensara) for data retrieval',
]
for point in arch_points:
    doc.add_paragraph(point, style='List Bullet')

add_heading_with_color(doc, '2.3 Component Breakdown', 2)
doc.add_paragraph('Main components of the system:')

components = [
    ('API Server', 'FastAPI application serving HTTP endpoints'),
    ('Templates Engine', 'Jinja2 templates rendering dynamic HTML pages'),
    ('Router Module', 'API route handlers for all endpoints'),
    ('Data Models', 'Pydantic models for request/response validation'),
    ('External Integrations', 'HTTPX clients for third-party API communication'),
]

for comp_name, comp_desc in components:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(comp_name).bold = True
    p.add_run(': ' + comp_desc)

add_heading_with_color(doc, '2.4 Directory Structure', 2)
doc.add_paragraph('Project file organization:')
structure = '''
movie-2/
├── app/
│   └── main.py                 # Application entry point
├── api/
│   ├── index.py               # FastAPI routes and logic
│   └── templates/
│       ├── index.html         # Homepage
│       ├── search.html        # Search interface
│       ├── movie.html         # Movie details page
│       ├── watchlist.html     # Watchlist management
│       └── profile.html       # User profile
├── requirements.txt           # Python dependencies
├── Start_CINEVIEW.bat        # Windows batch startup script
└── vercel.json               # Deployment configuration
'''
doc.add_paragraph(structure, style='No Spacing')

doc.add_page_break()

# Chapter 3: Installation & Setup
add_heading_with_color(doc, '3. Installation & Setup Guide', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '3.1 System Requirements', 2)
doc.add_paragraph('Before installing CINEVIEW, ensure you have:')
requirements = [
    'Python 3.8 or higher',
    'pip (Python package manager)',
    'Modern web browser (Chrome, Firefox, Safari, Edge)',
    'Windows, macOS, or Linux operating system',
    'Internet connection for API integrations',
    'Minimum 2GB RAM available',
    'At least 500MB disk space',
]
for req in requirements:
    doc.add_paragraph(req, style='List Bullet')

add_heading_with_color(doc, '3.2 Installation Steps', 2)
doc.add_paragraph('Follow these steps to install CINEVIEW:')

steps = [
    ('Clone or Download Project', 'Download the project files from the repository'),
    ('Install Python Packages', 'Run: pip install -r requirements.txt'),
    ('Verify Installation', 'Run: python -m pip list to verify all packages'),
    ('Navigate to Project', 'cd path/to/movie-2'),
    ('Start the Server', 'On Windows: .\\Start_CINEVIEW.bat or python app/main.py'),
    ('Open Browser', 'Navigate to http://127.0.0.1:8000'),
]

for i, (step, desc) in enumerate(steps, 1):
    p = doc.add_paragraph(f'{i}. {step}', style='List Number')
    doc.add_paragraph(desc, style='List Bullet')

add_heading_with_color(doc, '3.3 Configuration', 2)
doc.add_paragraph('CINEVIEW requires minimal configuration:')
doc.add_paragraph('The application uses environment variables for sensitive data. Key configurations include:')

config_items = [
    'TMDB API Key: Required for movie database access',
    'Gensara API Key: Required for AI recommendation engine',
    'Server Host: Default 127.0.0.1 (localhost)',
    'Server Port: Default 8000',
]
for item in config_items:
    doc.add_paragraph(item, style='List Bullet')

add_heading_with_color(doc, '3.4 Environment Variables', 2)
doc.add_paragraph('Key environment variables (stored securely):')
env_vars = '''
GENSARA_API_KEY=gk_live_Rc8Qwu9QB18lxARfioW4yS08qQInVLJhQTceHd-m00I
GENSARA_PROMPT_ID=0f28cd6c-fe6b-11f0-9b23-baae711029b4
TMDB_API_KEY=e50d260ac27322dcf12f1082041140f3
GENSARA_URL=https://api.gensaralabs.com/api/chat
TMDB_BASE=https://api.themoviedb.org/3
'''
doc.add_paragraph(env_vars, style='No Spacing')

doc.add_page_break()

# Chapter 4: API Documentation
add_heading_with_color(doc, '4. API Documentation', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '4.1 API Overview', 2)
doc.add_paragraph(
    'CINEVIEW provides a comprehensive REST API for retrieving movie information, recommendations, and managing user data. '
    'All endpoints are asynchronous and return JSON responses.'
)

add_heading_with_color(doc, '4.2 Base URL', 2)
doc.add_paragraph('http://127.0.0.1:8000')

add_heading_with_color(doc, '4.3 Endpoints Reference', 2)
doc.add_paragraph('Core API endpoints:')

# Endpoints table
endpoints_table = doc.add_table(rows=9, cols=3)
endpoints_table.style = 'Light Grid Accent 1'
header = endpoints_table.rows[0].cells
header[0].text = 'Endpoint'
header[1].text = 'Method'
header[2].text = 'Description'

endpoints_data = [
    ('/', 'GET', 'Homepage'),
    ('/search', 'GET', 'Search interface'),
    ('/movie', 'GET', 'Movie details page'),
    ('/watchlist', 'GET', 'User watchlist page'),
    ('/profile', 'GET', 'User profile page'),
    ('/health', 'GET', 'Health check endpoint'),
    ('/api/featured', 'GET', 'Get featured/trending movie'),
    ('/api/recommendations', 'GET', 'Get AI recommendations'),
]

for i, (endpoint, method, desc) in enumerate(endpoints_data, 1):
    cells = endpoints_table.rows[i].cells
    cells[0].text = endpoint
    cells[1].text = method
    cells[2].text = desc

doc.add_paragraph()

add_heading_with_color(doc, '4.4 Request/Response Examples', 2)

doc.add_paragraph('Featured Movie Endpoint:')
example_request = '''
GET /api/featured
Response: 200 OK
{
    "id": 12345,
    "title": "Movie Title",
    "poster": "https://image.tmdb.org/t/p/w500/...",
    "backdrop": "https://image.tmdb.org/t/p/w1280/...",
    "rating": 8.5,
    "overview": "Movie description...",
    "year": "2024",
    "genre_ids": [28, 12, 35]
}
'''
doc.add_paragraph(example_request, style='No Spacing')

add_heading_with_color(doc, '4.5 Error Handling', 2)
doc.add_paragraph('The API returns appropriate HTTP status codes:')

error_codes = [
    ('200', 'OK - Request successful'),
    ('400', 'Bad Request - Invalid parameters'),
    ('404', 'Not Found - Resource not found'),
    ('500', 'Internal Server Error - Server error'),
]

for code, desc in error_codes:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(code).bold = True
    p.add_run(': ' + desc)

doc.add_page_break()

# Chapter 5: User Guide
add_heading_with_color(doc, '5. User Guide & Interface', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '5.1 Getting Started', 2)
doc.add_paragraph('Welcome to CINEVIEW! Follow these steps to get started:')

getting_started = [
    'Open http://127.0.0.1:8000 in your web browser',
    'Browse the homepage to see trending movies',
    'Explore different movie categories using the navigation menu',
    'Use the search functionality to find specific movies',
    'Click on any movie to view detailed information',
]

for step in getting_started:
    doc.add_paragraph(step, style='List Number')

add_heading_with_color(doc, '5.2 Navigation Guide', 2)
doc.add_paragraph('CINEVIEW interface consists of:')

nav_items = [
    ('Homepage', 'Main landing page with trending and featured movies'),
    ('Search', 'Full-text search functionality with advanced filters'),
    ('Movie Details', 'Comprehensive information for each movie'),
    ('Watchlist', 'Personal collection of movies to watch'),
    ('Profile', 'User preferences and account settings'),
]

for nav_name, nav_desc in nav_items:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(nav_name).bold = True
    p.add_run(': ' + nav_desc)

add_heading_with_color(doc, '5.3 Features Tutorial', 2)
doc.add_paragraph('Main features and how to use them:')

doc.add_paragraph('Searching for Movies:', style='List Bullet')
doc.add_paragraph('Enter keywords in the search box, filter by genre, sort by rating or release date')

doc.add_paragraph('Creating a Watchlist:', style='List Bullet')
doc.add_paragraph('Click "Add to Watchlist" on any movie to save it for later')

doc.add_paragraph('Getting Recommendations:', style='List Bullet')
doc.add_paragraph('View personalized recommendations based on your viewing history and preferences')

doc.add_paragraph('Managing Profile:', style='List Bullet')
doc.add_paragraph('Update your preferences and notification settings in the profile section')

add_heading_with_color(doc, '5.4 Tips and Tricks', 2)
tips = [
    'Use filters to narrow down search results and find exactly what you\'re looking for',
    'Add movies to your watchlist for easy access later',
    'Check trending movies daily to discover new releases',
    'Sort results by rating to find highly-rated movies first',
    'Use keyboard shortcuts for faster navigation',
]
for tip in tips:
    doc.add_paragraph(tip, style='List Bullet')

doc.add_page_break()

# Chapter 6: Technical Implementation
add_heading_with_color(doc, '6. Technical Implementation', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '6.1 Frontend Architecture', 2)
doc.add_paragraph(
    'The frontend is built with HTML5, CSS3, and vanilla JavaScript, ensuring compatibility and performance. '
    'Templates are rendered server-side using Jinja2.'
)

frontend_features = [
    'Responsive design for all screen sizes',
    'Dynamic content loading without page refresh',
    'Client-side form validation and error handling',
    'Smooth animations and transitions',
    'Accessibility features for users with disabilities',
]
for feat in frontend_features:
    doc.add_paragraph(feat, style='List Bullet')

add_heading_with_color(doc, '6.2 Backend Services', 2)
doc.add_paragraph('FastAPI provides high-performance async request handling:')

backend_features = [
    'Asynchronous request processing using asyncio',
    'Automatic API documentation with Swagger UI',
    'Request validation with Pydantic models',
    'CORS handling for cross-origin requests',
    'Structured logging and error tracking',
]
for feat in backend_features:
    doc.add_paragraph(feat, style='List Bullet')

add_heading_with_color(doc, '6.3 Integration with External APIs', 2)
doc.add_paragraph('CINEVIEW integrates with two major external services:')

doc.add_paragraph('The Movie Database (TMDB) API:', style='List Bullet')
doc.add_paragraph('Provides comprehensive movie data including titles, descriptions, ratings, and images')

doc.add_paragraph('Gensara AI API:', style='List Bullet')
doc.add_paragraph('Powers intelligent recommendations using natural language processing')

add_heading_with_color(doc, '6.4 Performance Optimization', 2)
doc.add_paragraph('CINEVIEW implements multiple optimization strategies:')

optimizations = [
    'Async/await patterns for non-blocking operations',
    'Response caching to reduce API calls',
    'Lazy loading of images and content',
    'Database query optimization',
    'CDN integration for static assets',
    'Compression of responses and assets',
]
for opt in optimizations:
    doc.add_paragraph(opt, style='List Bullet')

doc.add_page_break()

# Chapter 7: Deployment & Maintenance
add_heading_with_color(doc, '7. Deployment & Maintenance', 1, RGBColor(220, 20, 60))

add_heading_with_color(doc, '7.1 Deployment Instructions', 2)
doc.add_paragraph('CINEVIEW can be deployed to various platforms:')

doc.add_paragraph('Local Development:', style='List Bullet')
doc.add_paragraph('Run Start_CINEVIEW.bat or python app/main.py')

doc.add_paragraph('Vercel Cloud Platform:', style='List Bullet')
doc.add_paragraph('Deploy using vercel.json configuration file for automatic CI/CD')

doc.add_paragraph('Docker Deployment:', style='List Bullet')
doc.add_paragraph('Create Dockerfile for containerized deployment')

add_heading_with_color(doc, '7.2 Monitoring and Logging', 2)
doc.add_paragraph('Best practices for monitoring:')

monitoring = [
    'Monitor server logs for errors and warnings',
    'Track API response times and performance metrics',
    'Set up alerts for high error rates or downtime',
    'Log all user interactions for analytics',
    'Regular backup of user data and watchlists',
]
for item in monitoring:
    doc.add_paragraph(item, style='List Bullet')

add_heading_with_color(doc, '7.3 Troubleshooting', 2)
doc.add_paragraph('Common issues and solutions:')

issues = [
    ('Connection Refused', 'Ensure the server is running and port 8000 is available'),
    ('API Errors', 'Verify API keys are valid and have not expired'),
    ('Template Not Found', 'Check templates are in correct directory'),
    ('Slow Performance', 'Clear cache and check network connectivity'),
    ('Import Errors', 'Verify all requirements installed with pip install -r requirements.txt'),
]

for issue, solution in issues:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(issue).bold = True
    p.add_run(': ' + solution)

add_heading_with_color(doc, '7.4 Maintenance Schedule', 2)
doc.add_paragraph('Regular maintenance tasks:')

maintenance = [
    'Weekly: Review logs and monitor performance metrics',
    'Monthly: Update dependencies to latest stable versions',
    'Quarterly: Security audit and vulnerability assessment',
    'Semi-annually: Database optimization and cleanup',
    'Annually: Full system review and architecture assessment',
]

for task in maintenance:
    doc.add_paragraph(task, style='List Bullet')

doc.add_page_break()

# Conclusion
add_heading_with_color(doc, 'Conclusion', 1, RGBColor(220, 20, 60))
doc.add_paragraph(
    'CINEVIEW represents a modern approach to movie discovery by combining artificial intelligence, '
    'real-time data integration, and user-centric design. The platform is built on a scalable, maintainable architecture '
    'that can grow with user demands.'
)

doc.add_paragraph(
    'With its comprehensive feature set, intuitive interface, and robust backend infrastructure, CINEVIEW provides an excellent '
    'foundation for further enhancement and expansion into additional entertainment domains.'
)

doc.add_paragraph(
    'For support, questions, or feature requests, please refer to the technical documentation or contact the development team.'
)

# Save document
doc.save('CINEVIEW_Report.docx')
print('✓ Word document created: CINEVIEW_Report.docx')
