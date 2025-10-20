💳 Chapa Payment Integration – Django GraphQL CRM

This project integrates Chapa’s Payment Gateway API into a Django + GraphQL backend.
It demonstrates how to securely process payments, handle callbacks, and expose data via GraphQL endpoints — ideal for CRM or e-commerce systems built with Django.

🚀 Features

✅ Chapa Payment Integration

Initiates payments using Chapa’s API.

Verifies payment status after completion.

Handles payment callbacks securely.

✅ GraphQL API

Single endpoint for flexible queries and mutations.

Supports a hello test query returning "Hello, GraphQL!" to confirm setup.

✅ Clean Project Structure

Modularized into a main project (alx_backend_graphql_crm) and app (crm).

Easy to extend for customers, transactions, and invoices.

✅ Django + Graphene Setup

Built using graphene-django and django-filter for GraphQL support.

Includes CSRF-exempt GraphQL view for testing in GraphiQL UI.

🧰 Tech Stack
Component	Technology
Backend	Django 5.x
API Framework	Graphene-Django
Payment Gateway	Chapa API
Database	SQLite (default, can be switched to MySQL/PostgreSQL)
Language	Python 3.x

