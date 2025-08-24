#!/bin/bash

# =========================================================================
# MySQL Database Synchronization Script for Offline Environments
#
# This script creates a full backup of a specified MySQL database,
# including both schema (structure) and data. It is parameterized to accept
# database credentials and the database name from the command line.
# =========================================================================

# --- Parameter Validation ---
# Check if the correct number of arguments (user, password, database) are provided.
if [ "$#" -ne 3 ]; then
    echo "Usage: $0 <db_user> <db_password> <db_name>"
    exit 1
fi

# Assign command-line arguments to variables for clarity
DB_USER="$1"
DB_PASS="$2"
DB_NAME="$3"

# --- Configuration ---
# Define the backup file location and name. A timestamp ensures unique filenames.
BACKUP_DIR="/home/user/Documents/ade.wirawan-project"
BACKUP_FILE="${DB_NAME}_$(date +%Y-%m-%d_%H-%M-%S).sql"

# Create the backup directory if it doesn't exist
mkdir -p "$BACKUP_DIR"

echo "Starting database dump for '$DB_NAME' with user '$DB_USER'..."

# --- Core Dump Command ---
# The mysqldump command uses the variables passed from the command line.
mysqldump --user="$DB_USER" --password="$DB_PASS" --single-transaction --column-statistics=0 "$DB_NAME" > "$BACKUP_DIR/$BACKUP_FILE"

# --- Error Handling & Cleanup ---
if [ $? -eq 0 ]; then
    echo "Database dump successful."
    echo "Backup file created at: $BACKUP_DIR/$BACKUP_FILE"
    echo "Removing older backups (more than 7 days old)..."
    find "$BACKUP_DIR" -type f -name "${DB_NAME}*.sql" -mtime +7 -delete
    echo "Cleanup complete."
else
    echo "ERROR: Database dump failed. Please check credentials and permissions."
    exit 1
fi
