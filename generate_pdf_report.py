from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime

# Create PDF
pdf_filename = 'CINEVIEW_Report.pdf'
doc = SimpleDocTemplate(pdf_filename, pagesize=letter, rightMargin=0.75*inch, leftMargin=0.75*inch,
                        topMargin=0.75*inch, bottomMargin=0.75*inch)

# Container for PDF elements
elements = []

# Define styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=48,
    textColor=colors.HexColor('#DC143C'),
    spaceAfter=30,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

subtitle_style = ParagraphStyle(
    'CustomSubtitle',
    parent=styles['Heading2'],
    fontSize=24,
    textColor=colors.HexColor('#4682B4'),
    spaceAfter=20,
    alignment=TA_CENTER
)

heading1_style = ParagraphStyle(
    'CustomH1',
    parent=styles['Heading1'],
    fontSize=18,
    textColor=colors.HexColor('#DC143C'),
    spaceAfter=12,
    spaceBefore=12,
    fontName='Helvetica-Bold'
)

heading2_style = ParagraphStyle(
    'CustomH2',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#1F4788'),
    spaceAfter=10,
    spaceBefore=10,
    fontName='Helvetica-Bold'
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['BodyText'],
    fontSize=11,
    alignment=TA_JUSTIFY,
    spaceAfter=12
)

# Title Page
elements.append(Spacer(1, 1.5*inch))
elements.append(Paragraph('CINEVIEW', title_style))
elements.append(Paragraph('AI Movie Discovery Platform', subtitle_style))
elements.append(Spacer(1, 0.3*inch))
elements.append(Paragraph('Comprehensive Technical & Implementation Report', heading1_style))
elements.append(Spacer(1, 1*inch))
elements.append(Paragraph(f'Report Generated: {datetime.now().strftime("%B %d, %Y")}', body_style))
elements.append(PageBreak())

# Table of Contents
elements.append(Paragraph('Table of Contents', heading1_style))
toc_items = [
    '1. Introduction',
    '   1.1 Project Overview',
    '   1.2 Objectives and Goals',
    '   1.3 Key Features',
    '',
    '2. System Architecture & Design',
    '   2.1 Technology Stack',
    '   2.2 Architecture Overview',
    '   2.3 Component Breakdown',
    '   2.4 Directory Structure',
    '',
    '3. Installation & Setup Guide',
    '   3.1 System Requirements',
    '   3.2 Installation Steps',
    '   3.3 Configuration',
    '   3.4 Environment Variables',
    '',
    '4. API Documentation',
    '   4.1 API Overview',
    '   4.2 Base URL',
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

for item in toc_items:
    if item.strip():
        elements.append(Paragraph(item, body_style))
    else:
        elements.append(Spacer(1, 0.1*inch))

elements.append(PageBreak())

# Chapter 1: Introduction
elements.append(Paragraph('1. Introduction', heading1_style))
elements.append(Paragraph('1.1 Project Overview', heading2_style))
elements.append(Paragraph(
    'CINEVIEW is an innovative AI-powered movie discovery platform designed to revolutionize how users discover, '
    'explore, and manage their movie preferences. Built with cutting-edge technology, CINEVIEW combines artificial intelligence, '
    'real-time data aggregation, and intuitive user interface design to create a seamless entertainment discovery experience.',
    body_style
))
elements.append(Paragraph(
    'The platform integrates with The Movie Database (TMDB) API to provide comprehensive movie information, ratings, and recommendations. '
    'Users can search for movies, view detailed information, manage watchlists, and receive personalized recommendations based on their preferences and viewing history.',
    body_style
))

elements.append(Paragraph('1.2 Objectives and Goals', heading2_style))
objectives = [
    'Provide users with an intuitive interface for discovering movies across multiple genres and categories',
    'Deliver personalized movie recommendations using AI-powered algorithms',
    'Enable users to maintain personalized watchlists and track their viewing preferences',
    'Integrate multiple data sources to provide comprehensive and accurate movie information',
    'Ensure scalability and performance optimization for handling high user volumes',
    'Maintain data security and user privacy throughout the platform',
]
for obj in objectives:
    elements.append(Paragraph(f'• {obj}', body_style))

elements.append(Paragraph('1.3 Key Features', heading2_style))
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
for feat in features:
    elements.append(Paragraph(f'• {feat}', body_style))

elements.append(PageBreak())

# Chapter 2: System Architecture
elements.append(Paragraph('2. System Architecture & Design', heading1_style))
elements.append(Paragraph('2.1 Technology Stack', heading2_style))

tech_data = [
    ['Component', 'Technology'],
    ['Backend Framework', 'FastAPI (Python)'],
    ['Server', 'Uvicorn ASGI Server'],
    ['Frontend Framework', 'HTML5/CSS3/JavaScript'],
    ['Templating', 'Jinja2'],
    ['API Integration', 'HTTPX (Async HTTP Client)'],
    ['Data Validation', 'Pydantic'],
    ['External APIs', 'TMDB API, Gensara AI API'],
    ['Deployment', 'Vercel Cloud Platform'],
]

tech_table = Table(tech_data)
tech_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#DC143C')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 12),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ('FONTSIZE', (0, 1), (-1, -1), 10),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
]))
elements.append(tech_table)
elements.append(Spacer(1, 0.3*inch))

elements.append(Paragraph('2.2 Architecture Overview', heading2_style))
elements.append(Paragraph(
    'CINEVIEW follows a modern three-tier architecture pattern consisting of a presentation layer, application layer, and data integration layer. '
    'This separation of concerns ensures maintainability, scalability, and ease of testing.',
    body_style
))

elements.append(Paragraph('2.3 Component Breakdown', heading2_style))
components = [
    'API Server: FastAPI application serving HTTP endpoints',
    'Templates Engine: Jinja2 templates rendering dynamic HTML pages',
    'Router Module: API route handlers for all endpoints',
    'Data Models: Pydantic models for request/response validation',
    'External Integrations: HTTPX clients for third-party API communication',
]
for comp in components:
    elements.append(Paragraph(f'• {comp}', body_style))

elements.append(Paragraph('2.4 Directory Structure', heading2_style))
structure = '''movie-2/<br/>
├── app/<br/>
│   └── main.py (Application entry point)<br/>
├── api/<br/>
│   ├── index.py (FastAPI routes and logic)<br/>
│   └── templates/ (HTML templates)<br/>
├── requirements.txt (Python dependencies)<br/>
└── Start_CINEVIEW.bat (Startup script)'''
elements.append(Paragraph(structure, body_style))
elements.append(PageBreak())

# Chapter 3: Installation
elements.append(Paragraph('3. Installation & Setup Guide', heading1_style))
elements.append(Paragraph('3.1 System Requirements', heading2_style))
req_list = [
    'Python 3.8 or higher',
    'pip (Python package manager)',
    'Modern web browser (Chrome, Firefox, Safari, Edge)',
    'Windows, macOS, or Linux operating system',
    'Internet connection for API integrations',
    'Minimum 2GB RAM',
    'At least 500MB disk space',
]
for req in req_list:
    elements.append(Paragraph(f'• {req}', body_style))

elements.append(Paragraph('3.2 Installation Steps', heading2_style))
steps = [
    '1. Clone or Download Project - Download files from repository',
    '2. Install Python Packages - Run: pip install -r requirements.txt',
    '3. Navigate to Project - cd path/to/movie-2',
    '4. Start the Server - Run: python app/main.py',
    '5. Open Browser - Navigate to http://127.0.0.1:8000',
]
for step in steps:
    elements.append(Paragraph(step, body_style))

elements.append(Paragraph('3.3 Configuration & Environment Variables', heading2_style))
elements.append(Paragraph(
    'CINEVIEW requires API keys from TMDB and Gensara. These are configured as environment variables for security.',
    body_style
))

elements.append(PageBreak())

# Chapter 4: API Documentation
elements.append(Paragraph('4. API Documentation', heading1_style))
elements.append(Paragraph('4.1 API Overview', heading2_style))
elements.append(Paragraph(
    'CINEVIEW provides a comprehensive REST API for retrieving movie information, recommendations, and managing user data. '
    'All endpoints are asynchronous and return JSON responses.',
    body_style
))

elements.append(Paragraph('4.2 Base URL', heading2_style))
elements.append(Paragraph('http://127.0.0.1:8000', body_style))

elements.append(Paragraph('4.3 Endpoints Reference', heading2_style))
endpoints_data = [
    ['Endpoint', 'Method', 'Description'],
    ['/', 'GET', 'Homepage'],
    ['/search', 'GET', 'Search interface'],
    ['/movie', 'GET', 'Movie details page'],
    ['/watchlist', 'GET', 'User watchlist page'],
    ['/profile', 'GET', 'User profile page'],
    ['/api/featured', 'GET', 'Get featured/trending movie'],
    ['/api/recommendations', 'GET', 'Get AI recommendations'],
]

endpoints_table = Table(endpoints_data, colWidths=[2*inch, 1*inch, 2.5*inch])
endpoints_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4682B4')),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 10),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
    ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ('FONTSIZE', (0, 1), (-1, -1), 9),
]))
elements.append(endpoints_table)
elements.append(Spacer(1, 0.3*inch))

elements.append(Paragraph('4.4 Request/Response Examples', heading2_style))
elements.append(Paragraph('Featured Movie Endpoint:', body_style))
example = 'GET /api/featured returns a JSON object with id, title, poster, backdrop, rating, overview, year, and genre_ids.'
elements.append(Paragraph(example, body_style))

elements.append(Paragraph('4.5 Error Handling', heading2_style))
errors = [
    '200 - OK (Request successful)',
    '400 - Bad Request (Invalid parameters)',
    '404 - Not Found (Resource not found)',
    '500 - Internal Server Error',
]
for err in errors:
    elements.append(Paragraph(f'• {err}', body_style))

elements.append(PageBreak())

# Chapter 5: User Guide
elements.append(Paragraph('5. User Guide & Interface', heading1_style))
elements.append(Paragraph('5.1 Getting Started', heading2_style))
getting_started = [
    'Open http://127.0.0.1:8000 in your web browser',
    'Browse the homepage to see trending movies',
    'Explore different movie categories',
    'Use the search functionality to find specific movies',
    'Click on any movie to view detailed information',
]
for gs in getting_started:
    elements.append(Paragraph(f'• {gs}', body_style))

elements.append(Paragraph('5.2 Navigation Guide', heading2_style))
nav_items = [
    'Homepage: Main landing page with trending and featured movies',
    'Search: Full-text search functionality with advanced filters',
    'Movie Details: Comprehensive information for each movie',
    'Watchlist: Personal collection of movies to watch',
    'Profile: User preferences and account settings',
]
for nav in nav_items:
    elements.append(Paragraph(f'• {nav}', body_style))

elements.append(Paragraph('5.3 Features Tutorial', heading2_style))
features_tut = [
    'Searching for Movies: Enter keywords, filter by genre, sort by rating',
    'Creating a Watchlist: Click "Add to Watchlist" on any movie',
    'Getting Recommendations: View personalized suggestions',
    'Managing Profile: Update preferences in profile section',
]
for feat in features_tut:
    elements.append(Paragraph(f'• {feat}', body_style))

elements.append(Paragraph('5.4 Tips and Tricks', heading2_style))
tips = [
    'Use filters to narrow down search results',
    'Add movies to your watchlist for easy access',
    'Check trending movies daily for new releases',
    'Sort results by rating to find highly-rated movies',
]
for tip in tips:
    elements.append(Paragraph(f'• {tip}', body_style))

elements.append(PageBreak())

# Chapter 6: Technical Implementation
elements.append(Paragraph('6. Technical Implementation', heading1_style))
elements.append(Paragraph('6.1 Frontend Architecture', heading2_style))
elements.append(Paragraph(
    'The frontend is built with HTML5, CSS3, and vanilla JavaScript. Templates are rendered server-side using Jinja2 for dynamic content generation.',
    body_style
))

frontend_features = [
    'Responsive design for all screen sizes',
    'Dynamic content loading without page refresh',
    'Client-side form validation',
    'Smooth animations and transitions',
]
for feat in frontend_features:
    elements.append(Paragraph(f'• {feat}', body_style))

elements.append(Paragraph('6.2 Backend Services', heading2_style))
elements.append(Paragraph(
    'FastAPI provides high-performance async request handling with automatic API documentation and request validation.',
    body_style
))

backend_features = [
    'Asynchronous request processing using asyncio',
    'Automatic API documentation with Swagger UI',
    'Request validation with Pydantic models',
    'CORS handling for cross-origin requests',
]
for feat in backend_features:
    elements.append(Paragraph(f'• {feat}', body_style))

elements.append(Paragraph('6.3 Integration with External APIs', heading2_style))
elements.append(Paragraph(
    'TMDB API: Provides comprehensive movie data including titles, descriptions, ratings, and images.\n'
    'Gensara AI API: Powers intelligent recommendations using natural language processing.',
    body_style
))

elements.append(Paragraph('6.4 Performance Optimization', heading2_style))
optimizations = [
    'Async/await patterns for non-blocking operations',
    'Response caching to reduce API calls',
    'Lazy loading of images and content',
    'Database query optimization',
    'Compression of responses',
]
for opt in optimizations:
    elements.append(Paragraph(f'• {opt}', body_style))

elements.append(PageBreak())

# Chapter 7: Deployment & Maintenance
elements.append(Paragraph('7. Deployment & Maintenance', heading1_style))
elements.append(Paragraph('7.1 Deployment Instructions', heading2_style))
elements.append(Paragraph(
    'Local Development: Run python app/main.py for local testing.\n'
    'Vercel Cloud Platform: Deploy using vercel.json configuration for automatic CI/CD.\n'
    'Docker Deployment: Create Dockerfile for containerized deployment.',
    body_style
))

elements.append(Paragraph('7.2 Monitoring and Logging', heading2_style))
monitoring = [
    'Monitor server logs for errors and warnings',
    'Track API response times and performance',
    'Set up alerts for high error rates',
    'Regular backup of user data',
]
for item in monitoring:
    elements.append(Paragraph(f'• {item}', body_style))

elements.append(Paragraph('7.3 Troubleshooting', heading2_style))
issues = [
    'Connection Refused: Ensure server is running on port 8000',
    'API Errors: Verify API keys are valid',
    'Template Not Found: Check templates directory location',
    'Slow Performance: Clear cache and check network',
]
for issue in issues:
    elements.append(Paragraph(f'• {issue}', body_style))

elements.append(Paragraph('7.4 Maintenance Schedule', heading2_style))
maintenance = [
    'Weekly: Review logs and monitor performance',
    'Monthly: Update dependencies to latest versions',
    'Quarterly: Security audit and vulnerability assessment',
    'Semi-annually: Database optimization',
    'Annually: Full system review',
]
for task in maintenance:
    elements.append(Paragraph(f'• {task}', body_style))

elements.append(PageBreak())

# Conclusion
elements.append(Paragraph('Conclusion', heading1_style))
elements.append(Paragraph(
    'CINEVIEW represents a modern approach to movie discovery by combining artificial intelligence, '
    'real-time data integration, and user-centric design. The platform is built on a scalable, maintainable architecture.',
    body_style
))
elements.append(Paragraph(
    'With its comprehensive feature set, intuitive interface, and robust backend infrastructure, CINEVIEW provides '
    'an excellent foundation for further enhancement and expansion.',
    body_style
))

# Build PDF
doc.build(elements)
print(f'✓ PDF document created: {pdf_filename}')
