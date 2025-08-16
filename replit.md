# Flask URL Shortener

## Overview

This is a complete, self-contained URL shortener web application built with Python and Flask. The application allows users to convert long URLs into short, shareable 6-character alphanumeric codes with automatic redirect functionality. It features deduplication (returns existing short URL if already shortened), proper error handling, and a responsive Bootstrap-powered dark theme interface.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask with SQLAlchemy ORM for database operations
- **Database Model**: Single `Urls` table with columns for ID, long URL, and unique 6-character short code
- **Short Code Generation**: Random alphanumeric string generation with uniqueness validation
- **URL Deduplication**: Checks for existing URLs before creating new short codes
- **Error Handling**: 404 responses for non-existent short codes, flash messaging for user feedback

### Frontend Architecture
- **Template Engine**: Jinja2 templates with base template inheritance
- **Styling**: Bootstrap 5.3.2 with Replit dark theme
- **Icons**: Font Awesome for visual enhancement
- **Responsive Design**: Mobile-first approach with Bootstrap grid system
- **User Interface**: Single-page form interface with real-time feedback via flash messages

### Database Design
- **Storage**: SQLite database (configurable to PostgreSQL via environment variables)
- **Schema**: Simple two-column mapping between long URLs and short codes
- **Indexing**: Short code column is indexed for fast lookups
- **Connection Management**: Pool recycling and pre-ping for connection reliability

### Application Flow
- **URL Shortening**: POST to root route generates unique short code and stores mapping
- **Redirect Service**: GET requests to `/<short_code>` perform 301 redirects to original URLs
- **Deduplication Logic**: Returns existing short URL if long URL already exists in database
- **Validation**: URL format validation and empty form handling with user feedback

## External Dependencies

### Python Packages
- **Flask**: Web framework for routing and request handling
- **Flask-SQLAlchemy**: Database ORM for URL mapping storage
- **Werkzeug**: WSGI utilities including ProxyFix middleware

### Frontend Libraries
- **Bootstrap 5.3.2**: CSS framework via CDN for responsive design
- **Font Awesome 6.0.0**: Icon library via CDN for UI enhancement
- **Replit Bootstrap Theme**: Custom dark theme for Replit environment

### Database Support
- **SQLite**: Default local database (file-based)
- **PostgreSQL**: Optional via DATABASE_URL environment variable (with automatic URL correction for compatibility)

### Environment Configuration
- **SESSION_SECRET**: Flask secret key for session management
- **DATABASE_URL**: Optional database connection string (supports PostgreSQL with automatic postgres:// to postgresql:// conversion)