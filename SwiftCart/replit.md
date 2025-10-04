# ShopEasy E-commerce Platform

## Overview

ShopEasy is a web-based e-commerce platform built with Flask that provides a complete online shopping experience. The application features product browsing, shopping cart functionality, user authentication, and checkout capabilities. It's designed as a single-page application with responsive design and serves Nike Air Max shoes as sample products.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Single-Page Application (SPA)**: Uses vanilla JavaScript for dynamic content loading and user interactions
- **Responsive Design**: Mobile-first approach with hamburger menu for mobile navigation
- **Client-Side State Management**: Shopping cart and user session state managed in browser localStorage
- **Modular JavaScript**: Separate functions for product loading, cart management, authentication, and modal handling
- **CSS Architecture**: Component-based styling with separate files for organization

### Backend Architecture
- **Flask Web Framework**: Lightweight Python web framework serving as the main application server
- **Session-Based Authentication**: Uses Flask-Session with filesystem storage for user session management
- **RESTful API Design**: API endpoints for products, cart operations, and user authentication
- **CORS Configuration**: Cross-origin resource sharing configured for local development and Replit deployment
- **Static File Serving**: Flask serves CSS, JavaScript, and image assets directly

### Data Storage Solutions
- **In-Memory Product Data**: Sample product catalog stored as Python list/dictionary structures
- **Filesystem Sessions**: User sessions stored in server filesystem via Flask-Session
- **No Database**: Current implementation uses in-memory data structures for simplicity

### Authentication and Authorization
- **Session-Based Auth**: Uses Flask sessions with signed cookies for security
- **Password Hashing**: bcrypt integration for secure password storage (infrastructure ready)
- **Session Configuration**: 1-hour session lifetime with secure cookie settings
- **CORS Security**: Restricted origins for cross-origin requests

## External Dependencies

### Python Packages
- **Flask**: Core web framework for routing and request handling
- **Flask-CORS**: Cross-origin resource sharing support for API access
- **Flask-Session**: Server-side session management
- **bcrypt**: Password hashing library for user authentication

### Frontend Libraries
- **Font Awesome 6.0.0**: Icon library for UI elements (shopping cart, navigation icons)
- **CDN Delivery**: External CDN for icon fonts to reduce bundle size

### Development Environment
- **Replit Integration**: Configured for Replit hosting with environment variable support
- **Environment Variables**: SESSION_SECRET, REPL_ID, REPL_OWNER for deployment configuration
- **Local Development**: Support for localhost testing with CORS configuration

### Static Assets
- **Product Images**: Currently uses placeholder images, with infrastructure for local image serving
- **CSS/JS Organization**: Structured static file organization in `/static/css/` and `/static/js/` directories