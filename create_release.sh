#!/bin/bash

# Get the new version number
NEW_VERSION=$1

if [ -z "$NEW_VERSION" ]; then
    echo "Usage: $0 <new_version>"
    echo "Example: $0 1.2.3"
    exit 1
fi

# Update setup.py
if [ -f "setup.py" ]; then
    sed -i.bak "s/version=['\"][^'\"]*['\"]/version='$NEW_VERSION'/" setup.py
    echo "Updated setup.py to version $NEW_VERSION"
fi

# Update __init__.py
if [ -f "payspace_sdk/__init__.py" ]; then
    sed -i.bak "s/__version__[[:space:]]*=[[:space:]]*['\"][^'\"]*['\"]/__version__ = '$NEW_VERSION'/" payspace_sdk/__init__.py
    echo "Updated payspace_sdk/__init__.py to version $NEW_VERSION"
fi

# Clean up backup files
rm -f setup.py.bak payspace_sdk/__init__.py.bak

echo "Version update complete!"