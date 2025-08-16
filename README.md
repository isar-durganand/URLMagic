# Flask URL Shortener

A complete, self-contained URL shortener web application built with Python and Flask. This application allows users to convert long URLs into short, shareable links with automatic redirect functionality.

## Features

- **URL Shortening**: Convert long URLs into 6-character alphanumeric short codes
- **Automatic Deduplication**: Returns existing short URL if the long URL has already been shortened
- **Redirect Service**: Short URLs automatically redirect to the original long URL with 301 status
- **Error Handling**: Proper 404 handling for non-existent short codes
- **User Feedback**: Flash messaging system for user notifications
- **Responsive Design**: Bootstrap-powered responsive interface with dark theme
- **Database Persistence**: SQLite database for storing URL mappings

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd flask_url_shortener
