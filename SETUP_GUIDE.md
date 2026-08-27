# 🔐 Google Cloud Setup Guide

This guide will help you set up Google Cloud Translation API credentials for the Caption Generator.

## Prerequisites

- Google Cloud Account (create one at https://console.cloud.google.com)
- Billing enabled on your Google Cloud project

## Step-by-Step Setup

### 1. Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click on the project dropdown at the top
3. Click **NEW PROJECT**
4. Enter a project name (e.g., "Caption Generator")
5. Click **CREATE**
6. Wait for the project to be created and select it

### 2. Enable Translation API

1. In the Cloud Console, go to **APIs & Services** → **Library**
2. Search for **"Cloud Translation API"**
3. Click on it
4. Click **ENABLE**

### 3. Create a Service Account

1. Go to **APIs & Services** → **Credentials**
2. Click **+ CREATE CREDENTIALS**
3. Choose **Service Account**
4. Fill in the details:
   - Service account name: `caption-generator`
   - Service account ID: (auto-filled)
   - Description: "For Caption Generator translation"
5. Click **CREATE AND CONTINUE**
6. Click **CONTINUE** again (skip optional steps)
7. Click **DONE**

### 4. Create and Download the Key

1. On the Service Accounts page, click the service account you just created
2. Go to the **KEYS** tab
3. Click **ADD KEY** → **Create new key**
4. Choose **JSON**
5. Click **CREATE**
6. The JSON file will be downloaded automatically - **save it securely**

### 5. Set up Environment Variable

#### On macOS/Linux:

```bash
# Copy the JSON file to a safe location
mkdir -p ~/.config/gcloud
cp /path/to/downloaded/credentials.json ~/.config/gcloud/caption-generator-key.json

# Add to your shell profile (~/.bashrc, ~/.zshrc, or ~/.bash_profile)
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/gcloud/caption-generator-key.json"

# Reload your shell
source ~/.bashrc  # or ~/.zshrc
```

#### On Windows:

```powershell
# Copy the JSON file to a safe location
mkdir %APPDATA%\gcloud
# Copy the JSON file to: %APPDATA%\gcloud\caption-generator-key.json

# Set environment variable (permanent)
setx GOOGLE_APPLICATION_CREDENTIALS "%APPDATA%\gcloud\caption-generator-key.json"

# Restart your terminal
```

### 6. Verify the Setup

```bash
# Test if credentials are properly set
cd "/Users/satyammaurya/Caption maker"
source venv/bin/activate
python maker.py translate-captions sample.srt --format combined
```

If successful, you should see output like:
```
🎬 Caption Generator - Starting translation...
📋 Detected format: srt
✓ Parsed 5 captions
🔄 Translating captions...
  Progress: 1/5
✓ Translation complete!
✓ Written to sample_translated.srt
```

## Troubleshooting

### "Your default credentials were not found"

- Verify the JSON file path is correct
- Check that `GOOGLE_APPLICATION_CREDENTIALS` environment variable is set:
  ```bash
  echo $GOOGLE_APPLICATION_CREDENTIALS  # macOS/Linux
  echo %GOOGLE_APPLICATION_CREDENTIALS%  # Windows
  ```

### "Permission denied (403)"

- Ensure the service account has the "Cloud Translation API Client" role
- Check that billing is enabled on your project

### "Resource has been exhausted" or rate limit errors

- You may have exceeded the free tier quota
- Check your API quota at: APIs & Services → Quotas

## Google Cloud Pricing

**Google Cloud Translation** offers:
- **Free tier**: 500,000 characters per month
- **Paid**: $15 per million characters after free tier

For caption translation:
- ~10 characters per caption average
- 100 captions = ~1,000 characters
- Your free tier covers ~500 translations of typical captions per month

## Security Best Practices

⚠️ **Important**: Never commit the JSON key file to version control!

1. Add to `.gitignore`:
   ```bash
   echo "*.json" >> .gitignore  # Keep all JSON files out of git
   ```

2. Store the key securely:
   - Keep it in your home directory (~/.config or %APPDATA%)
   - Set proper file permissions (600 on macOS/Linux)
   - Don't share it with anyone

3. Rotate keys periodically:
   - Delete old keys from the Service Account
   - Create new ones and update your environment variable

## Advanced: Using Service Account Key Directly

Instead of environment variables, you can also specify the credentials in your Python code:

```python
from google.cloud import translate_v2
import os

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = '/path/to/credentials.json'
client = translate_v2.Client()
```

## Support

If you encounter issues:
1. Check the [Google Cloud Documentation](https://cloud.google.com/docs/authentication/application-default-credentials)
2. Review [Translation API docs](https://cloud.google.com/translate/docs)
3. Contact Google Cloud Support

---

Once credentials are set up, you can use the Caption Generator freely!
