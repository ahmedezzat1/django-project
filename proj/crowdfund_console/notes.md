# Notes & Optional Improvements

This document lists some potential trade-offs made during development and suggestions for future improvements.

## Trade-offs

-   **Email Backend:** The project is configured to use Django's `console.EmailBackend`. This is great for local development as it prints email content directly to the console, but it's not suitable for production.
-   **Static Files:** Static files are served directly by Django. In a production environment, it's more efficient to have a dedicated web server like Nginx handle static file serving.
-   **Database:** SQLite is used for simplicity and ease of setup. For a production application that handles concurrent requests, a more robust database like PostgreSQL is recommended.
-   **Security:** The `SECRET_KEY` is provided in the `.env` file and the `DEBUG` flag is on by default. For production, `DEBUG` must be turned off and the `SECRET_KEY` should be managed securely (e.g., using a secret management service).

## Optional Improvements

-   **Real Email Provider:** Integrate a real email sending service like SendGrid, Mailgun, or Amazon SES to handle account activation and other notifications in a production environment.
-   **Donations/Pledges:** The core feature of a crowd-funding app is missing: donations. This would involve:
    -   A `Donation` model (linking a user, a project, and an amount).
    -   Integration with a payment gateway (e.g., Stripe, PayPal).
    -   Views and logic to handle pledges and track project funding progress.
-   **Project Categories:** Add a `Category` model to organize projects (e.g., Technology, Arts, Community). This would involve a `ForeignKey` from `Project` to `Category` and filtering by category in the list view.
-   **User Profiles:** Enhance user profiles with avatars, bios, and a history of created and backed projects.
-   **Comments and Updates:** Allow project owners to post updates and users to leave comments on project pages.
-   **REST API:** Build a RESTful API using Django Rest Framework to allow third-party integrations or a separate frontend application (e.g., built with React or Vue.js).
-   **Dockerization:** The project could be containerized using Docker and Docker Compose for easier setup and deployment consistency across different environments.
-   **Advanced Search:** Implement more advanced search and filtering on the project list page (e.g., by keyword, status, funding progress).
-   **Admin Enhancements:** Improve the Django admin interface for managing users, projects, and other models.
