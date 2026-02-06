#!/usr/bin/env python
"""
Script to create sample magazine data for St. Joseph Province website
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stjoseph.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from api.models import Resource

def create_magazines():
    """Create sample digital magazines"""
    magazines = [
        {
            'title': 'Holy Cross News Note - Winter 2024',
            'category': 'magazines',
            'description': 'Annual publication of St. Joseph Province featuring news from all schools and ministries.',
            'file_size': '4.2 MB',
            'thumbnail': 'https://images.unsplash.com/photo-1544027993-37dbfe43562a?w=400',
        },
        {
            'title': 'Holy Cross News Note - Summer 2023',
            'category': 'magazines',
            'description': 'A special edition focused on the Silver Jubilee celebrations and historical milestones.',
            'file_size': '3.8 MB',
            'thumbnail': 'https://images.unsplash.com/photo-1504052434569-70ad5836ab65?w=400',
        },
        {
            'title': 'Holy Cross News Note - Winter 2022',
            'category': 'magazines',
            'description': 'Highlights of pastoral work and social service projects across Bangladesh.',
            'file_size': '3.5 MB',
            'thumbnail': 'https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=400',
        },
    ]
    
    for mag_data in magazines:
        # Create a dummy file path since we don't have real files
        # In a real app, these would be uploaded via admin
        Resource.objects.get_or_create(
            title=mag_data['title'],
            defaults={
                'category': mag_data['category'],
                'description': mag_data['description'],
                'file_size': mag_data['file_size'],
                'thumbnail': mag_data['thumbnail'],
                'file': 'resources/sample_magazine.pdf' # Placeholder
            }
        )
    print(f"Created {len(magazines)} magazine resources")

if __name__ == '__main__':
    create_magazines()
