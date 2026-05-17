# VIBE FUNDS - Banking Application

A professional banking web application built with Python Flask, featuring user authentication, money transfers, and transaction history.

## Features

- **User Authentication**: Secure signup and login system
- **Dashboard**: Account balance, transaction statistics, and recent activity
- **Send Money**: Transfer funds to other users by username
- **Receive Money**: Request funds from other users
- **Transaction History**: Complete record of all transfers
- **Mock Data**: Pre-populated with sample users and transactions
- **Professional Design**: Clean, modern interface with responsive design

## Mock Users

| Username | Password | Full Name | Balance |
|----------|----------|-----------|---------|
| john_smith | password123 | John Smith | $5,000.00 |
| sarah_jones | password123 | Sarah Jones | $3,500.00 |
| mike_wilson | password123 | Mike Wilson | $8,200.00 |
| emma_davis | password123 | Emma Davis | $4,100.00 |

## Local Development

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

3. **Access the Application**:
   Open your browser and go to: `http://localhost:5000`

## 🚀 Free Hosting Deployment

### Option 1: Render.com (Recommended)

1. **Create a Render Account**:
   - Go to [render.com](https://render.com)
   - Sign up for a free account

2. **Connect Your Repository**:
   - Create a new GitHub repository
   - Upload all files from the `banking app` folder to your repository
   - Make sure to include:
     - `app.py`
     - `requirements.txt`
     - `render.yaml`
     - `templates/` folder
     - `static/` folder

3. **Deploy on Render**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure the service:
     - **Name**: `vibe-funds-banking`
     - **Runtime**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python app.py`
   - Add environment variable:
     - **Key**: `SECRET_KEY`
     - **Value**: Generate a random secret key (you can use an online generator)

4. **Deploy**:
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Your app will be available at: `https://your-app-name.onrender.com`

### Option 2: Railway

1. **Create a Railway Account**:
   - Go to [railway.app](https://railway.app)
   - Sign up for a free account

2. **Deploy**:
   - Click "New Project" → "Deploy from GitHub repo"
   - Connect your repository
   - Railway will automatically detect it's a Python app
   - Add environment variable: `SECRET_KEY` with a random value

3. **Access**:
   - Your app will get a Railway domain like: `https://vibe-funds.up.railway.app`

### Option 3: PythonAnywhere

1. **Create a PythonAnywhere Account**:
   - Go to [pythonanywhere.com](https://pythonanywhere.com)
   - Sign up for a free "Beginner" account

2. **Upload Files**:
   - Upload all files to your PythonAnywhere account
   - Create a virtual environment and install requirements

3. **Configure Web App**:
   - Go to "Web" tab
   - Add a new web app
   - Choose "Flask" and Python 3.10
   - Set the application path to your `app.py`
   - Add environment variables in the "Environment variables" section

4. **Access**:
   - Your app will be available at: `https://yourusername.pythonanywhere.com`

## Project Structure

```
banking-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── render.yaml           # Render deployment configuration
├── .gitignore            # Git ignore file
├── mock_data.json        # Mock data storage (created automatically)
├── README.md             # Documentation
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── send.html
│   ├── receive.html
│   └── transactions.html
└── static/               # Static assets
    ├── css/
    │   └── styles.css
    └── js/
        └── script.js
```

## Usage

1. **Sign Up**: Create a new account or use existing mock users
2. **Login**: Access your dashboard
3. **Send Money**: Transfer funds to other users by entering their username
4. **Request Money**: Send payment requests to other users
5. **View Transactions**: Check your complete transaction history

## Technical Details

- **Backend**: Python Flask with session management
- **Frontend**: HTML5, CSS3, JavaScript
- **Data Storage**: JSON file (mock data - not for production)
- **Styling**: Professional design with CSS custom properties
- **Responsive**: Mobile-friendly interface

## Security Notes

This is a demonstration application with mock data. In a production environment:
- Use a proper database (PostgreSQL, MySQL, etc.)
- Implement proper password hashing
- Add CSRF protection
- Use HTTPS
- Implement rate limiting
- Add proper input validation and sanitization

## License

This project is for educational purposes only.