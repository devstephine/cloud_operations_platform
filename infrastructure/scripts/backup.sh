#!/bin/bash
DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_DIR="./backups"
mkdir -p $BACKUP_DIR
BACKUP_FILE="$BACKUP_DIR/cloud_ops_backup_$DATE.db"

# Use Python's sqlite3 module for a safe hot-backup
python3 -c "import sqlite3; sqlite3.connect('cloud_ops.db').backup(sqlite3.connect('$BACKUP_FILE'))"
echo "Backup successfully created: $BACKUP_FILE"
