# Sparsh Medical — Dynamic Django E-commerce Starter

## Run on Windows in VS Code

1. Extract the ZIP file.
2. In VS Code, choose **File → Open Folder** and select `sparsh-medical-ecommerce`.
3. Open **Terminal → New Terminal**.
4. Run these commands one by one:

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If `py` is not recognized, use `python` instead.

Website: http://127.0.0.1:8000/  
Admin dashboard: http://127.0.0.1:8000/admin/

## Add your products

Log in to `/admin/` with the superuser created above. Add Categories first, then Products. Upload product images, set prices and stock, and tick **Prescription required** when appropriate.

## Included

- Dynamic product and category management
- Product photo uploads
- Search
- Product detail pages
- Shopping cart
- Checkout and order creation
- Prescription upload for items flagged as prescription-required
- Admin order management and status updates
- Responsive design for mobile and desktop

## Important limitations before real launch

This is a development starter, not a legally reviewed pharmacy platform. Online payments are not configured. Before accepting real medicine orders, confirm current Indian licensing, prescription, pharmacist, privacy, tax, consumer-protection and delivery requirements with the relevant authorities and qualified professionals. Ensure prescription orders are reviewed by authorized staff before dispensing. For live deployment, configure HTTPS, production secrets, secure file storage, backups and a payment provider using server-side credentials.
