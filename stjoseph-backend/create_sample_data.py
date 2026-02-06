#!/usr/bin/env python
"""
Script to create sample data for St. Joseph Province website
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stjoseph.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from api.models import (
    TeamMember, Brother, Obituary, Ministry, News,
    Resource, FAQ, Quote, HeroSlide, HistoryEvent
)


def create_team_members():
    """Create administration team members"""
    members = [
        {
            'name': 'Br. Ripon James Gomes, CSC',
            'role': 'provincial',
            'bio': 'Provincial Superior of St. Joseph Province since 2020.',
            'order': 1,
        },
        {
            'name': 'Br. Chandan Benedict Gomes, CSC',
            'role': 'vicar',
            'bio': 'Vicar Provincial of St. Joseph Province.',
            'order': 2,
        },
        {
            'name': 'Br. Subal Lawrence Rozario, CSC',
            'role': 'councilor',
            'bio': 'Councilor and former Provincial Superior.',
            'order': 3,
        },
        {
            'name': 'Br. Bikash Victor D\'Rozario, CSC',
            'role': 'treasurer',
            'bio': 'Treasurer of St. Joseph Province.',
            'order': 4,
        },
    ]
    
    for member_data in members:
        TeamMember.objects.get_or_create(
            name=member_data['name'],
            defaults=member_data
        )
    print(f"Created {len(members)} team members")


def create_brothers():
    """Create brothers directory"""
    brothers = [
        {'name': 'Br. Augustine Costa, CSC', 'current_ministry': 'St. Joseph Higher Secondary School', 'location': 'Dhaka'},
        {'name': 'Br. Benedict Gomes, CSC', 'current_ministry': 'Provincial Administration', 'location': 'Dhaka'},
        {'name': 'Br. Christopher D\'Rozario, CSC', 'current_ministry': 'Notre Dame College', 'location': 'Dhaka'},
        {'name': 'Br. Daniel Biswas, CSC', 'current_ministry': 'St. Joseph Technical School', 'location': 'Dhaka'},
        {'name': 'Br. Emmanuel Rozario, CSC', 'current_ministry': 'Mariam Ashram', 'location': 'Chittagong'},
        {'name': 'Br. Francis Gomes, CSC', 'current_ministry': 'Holy Cross High School', 'location': 'Bandarban'},
        {'name': 'Br. Gabriel Palma, CSC', 'current_ministry': 'Youth Formation', 'location': 'Dhaka'},
        {'name': 'Br. Henry Costa, CSC', 'current_ministry': 'St. Nicholas School', 'location': 'Chittagong'},
        {'name': 'Br. Ignatius D\'Rozario, CSC', 'current_ministry': 'Social Work', 'location': 'Khulna'},
        {'name': 'Br. James Gomes, CSC', 'current_ministry': 'Notre Dame University', 'location': 'Dhaka'},
        {'name': 'Br. Kevin Biswas, CSC', 'current_ministry': 'St. Placid\'s School', 'location': 'Chittagong'},
        {'name': 'Br. Lawrence Rozario, CSC', 'current_ministry': 'Provincial Council', 'location': 'Dhaka'},
        {'name': 'Br. Michael Costa, CSC', 'current_ministry': 'Technical Education', 'location': 'Dhaka'},
        {'name': 'Br. Nicholas Gomes, CSC', 'current_ministry': 'Pastoral Work', 'location': 'Sylhet'},
        {'name': 'Br. Patrick D\'Rozario, CSC', 'current_ministry': 'Education Ministry', 'location': 'Dhaka'},
    ]
    
    for brother_data in brothers:
        Brother.objects.get_or_create(
            name=brother_data['name'],
            defaults=brother_data
        )
    print(f"Created {len(brothers)} brothers")


def create_ministries():
    """Create ministries"""
    ministries = [
        {
            'name': 'St. Joseph Higher Secondary School',
            'category': 'education',
            'description': 'Premier educational institution providing quality education to students since 1954.',
            'location': '97 Asad Avenue, Mohammadpur, Dhaka',
            'district': 'Dhaka',
        },
        {
            'name': 'Notre Dame College',
            'category': 'education',
            'description': 'One of the most prestigious colleges in Bangladesh, founded in 1949.',
            'location': 'Toynbee Circular Road, Motijheel, Dhaka',
            'district': 'Dhaka',
        },
        {
            'name': 'St. Joseph Technical School',
            'category': 'education',
            'description': 'Technical and vocational training center for youth.',
            'location': 'Narinda, Dhaka',
            'district': 'Dhaka',
        },
        {
            'name': 'Mariam Ashram',
            'category': 'rehabilitation',
            'description': 'Rehabilitation center for the elderly and disabled, founded by Br. Flavian Laplante.',
            'location': 'Chittagong',
            'district': 'Chittagong',
        },
        {
            'name': 'Holy Cross Scholasticate',
            'category': 'formation',
            'description': 'Formation house for Holy Cross Brothers.',
            'location': 'Mohammadpur, Dhaka',
            'district': 'Dhaka',
        },
        {
            'name': 'Mercy Home',
            'category': 'social',
            'description': 'Home for the elderly and abandoned.',
            'location': 'Chennai, India',
            'district': 'International',
        },
        {
            'name': 'St. Nicholas School',
            'category': 'education',
            'description': 'Secondary school providing quality education.',
            'location': 'Chittagong',
            'district': 'Chittagong',
        },
        {
            'name': 'Holy Cross High School',
            'category': 'education',
            'description': 'Educational institution in the hill tracts.',
            'location': 'Bandarban',
            'district': 'Bandarban',
        },
    ]
    
    for ministry_data in ministries:
        Ministry.objects.get_or_create(
            name=ministry_data['name'],
            defaults=ministry_data
        )
    print(f"Created {len(ministries)} ministries")


def create_news():
    """Create news articles"""
    news_items = [
        {
            'title': 'St. Joseph Province Celebrates Silver Jubilee',
            'excerpt': 'The Holy Cross Brothers of St. Joseph Province celebrated their 25th Anniversary with great joy and gratitude.',
            'content': '''The Holy Cross Brothers of the Saint Joseph Province celebrated their province's 25th Anniversary on May 23-24, 2024. Joining the Province throughout the two days of celebration were other Holy Cross religious, members of other religious communities, educators, students, and other guests and well-wishers.

The celebrations began with Mass on the morning of May 23 at the Provincial House in Mohammadpur, Dhaka. The Most Rev. Kevin Randall, Apostolic Nuncio to Bangladesh, was the main celebrant.

Following the Mass, Br. Subal Lawrence Rozario, C.S.C., Superior of the Saint Joseph Province welcomed the gathering. Following a refreshment and cultural event led by the scholastic brothers, there was a panel discussion on the pastoral and educational work and leadership of the Holy Cross Brothers.''',
            'author': 'Provincial Communications',
            'is_featured': True,
        },
        {
            'title': 'Two Brothers Profess Final Vows',
            'excerpt': 'Br. Lenin Emmanuel Costa and Br. Partho Urban Palma made their Final Professions in the Congregation of Holy Cross.',
            'content': '''Br. Lenin Emmanuel Costa, C.S.C., and Br. Partho Urban Palma, C.S.C., made their Final Professions in the Congregation of Holy Cross on Friday, 16 January, in a Mass held in the auditorium of the Catholic Bishops' Conference of Bangladesh (CBCB) in Dhaka.

Their vows were received by Br. Ripon James Gomes, C.S.C., Superior of the St. Joseph Province to which both brothers belong.

The celebrations had actually begun the previous day, 15 January, with a time of Adoration, which began with the Br. Lenin and Br. Partho ceremonially brought before the altar along with their parents.''',
            'author': 'Formation Office',
            'is_featured': True,
        },
        {
            'title': 'New School Building Inaugurated',
            'excerpt': 'A new school building was inaugurated at St. Joseph Higher Secondary School campus.',
            'content': '''A state-of-the-art new school building was inaugurated at St. Joseph Higher Secondary School campus in Mohammadpur. The building will accommodate more students and provide better facilities for science and computer labs.

The inauguration ceremony was attended by distinguished guests including education officials, parents, and alumni of the institution.''',
            'author': 'School Administration',
            'is_featured': False,
        },
        {
            'title': 'Annual Retreat for Brothers',
            'excerpt': 'The annual retreat for all brothers of St. Joseph Province was held at Mariam Ashram.',
            'content': '''The annual retreat for all brothers of St. Joseph Province was held at Mariam Ashram in Chittagong. The retreat was led by renowned spiritual director Fr. Joseph Cruz.

The theme of the retreat was "Renewing Our Commitment to Holy Cross" and focused on the spirituality and charism of the Congregation.''',
            'author': 'Spiritual Director',
            'is_featured': False,
        },
    ]
    
    for news_data in news_items:
        News.objects.get_or_create(
            title=news_data['title'],
            defaults=news_data
        )
    print(f"Created {len(news_items)} news items")


def create_obituaries():
    """Create obituaries"""
    obituaries = [
        {
            'name': 'Br. Flavian Laplante, CSC',
            'date_of_death': '1976-01-15',
            'years_of_service': 45,
            'biography': '''Br. Flavian Laplante, C.S.C. was a beloved missionary who dedicated his life to serving the poor and marginalized in Bangladesh. He organized fishermen in the coastal area near Chittagong into cooperatives and built an orphanage and schools for them.

He was declared Servant of God and his cause for canonization is being pursued.''',
            'quote': 'To serve the poor is to serve Christ Himself.',
        },
        {
            'name': 'Br. Jude Costello, CSC',
            'date_of_death': '1985-03-20',
            'years_of_service': 38,
            'biography': '''Br. Jude Costello, C.S.C. was the founder of St. Joseph High School in 1954. He was a visionary educator who believed in providing quality education to all.

Under his leadership, the school grew from just four students to become one of the premier educational institutions in Dhaka.''',
        },
        {
            'name': 'Br. Fulgence Dougherty, CSC',
            'date_of_death': '1992-11-10',
            'years_of_service': 42,
            'biography': '''Br. Fulgence Dougherty, C.S.C. undertook the responsibility of constructing new buildings for St. Joseph School at Asad Gate. His dedication to the physical infrastructure of the province left a lasting legacy.''',
        },
    ]
    
    for obituary_data in obituaries:
        Obituary.objects.get_or_create(
            name=obituary_data['name'],
            defaults=obituary_data
        )
    print(f"Created {len(obituaries)} obituaries")


def create_faqs():
    """Create FAQs"""
    faqs = [
        {
            'question': 'What is St. Joseph Province?',
            'answer': '''St. Joseph Province is the religious society of the Brothers of Holy Cross in Bangladesh. It was established in 1998 and consists of 130 Brothers who serve in various apostolates, such as education, rehabilitation centers, youth formation, social work, and pastoral ministry.''',
            'order': 1,
        },
        {
            'question': 'How can I support the mission?',
            'answer': '''There are different ways you can support the mission of St. Joseph Province:

- Donate to the province fund
- Donate to the formation fund
- Donate to the Education fund
- Donate to the Development fund
- Donate to the poor fund
- Donate to the Mariam Ashram fund
- Donate to the Healthcare fund

Please contact us for more information on how to make a donation.''',
            'order': 2,
        },
        {
            'question': 'What is the formation process to become a Holy Cross Brother?',
            'answer': '''To become a Holy Cross Brother, you need to follow a process of discernment and formation that prepares you for a life of service to God and the Church as a religious brother. The process consists of several stages:

1. Aspirancy - Initial period of discernment
2. Postulancy - Living in community and learning about Holy Cross
3. Novitiate - Two years of intensive spiritual formation
4. Juniorate - Temporary vows and continuing education
5. Final Profession - Lifelong commitment to the Congregation''',
            'order': 3,
        },
        {
            'question': 'What educational institutions does St. Joseph Province run?',
            'answer': '''St. Joseph Province runs 22 schools, 2 technical schools, 10 hostels, 1 ashram (Retreat Center) and several development projects for the poor and marginalized communities. Some notable institutions include:

- St. Joseph Higher Secondary School, Dhaka
- St. Joseph Technical School, Dhaka
- St. Nicholas School, Chittagong
- Holy Cross High School, Bandarban''',
            'order': 4,
        },
    ]
    
    for faq_data in faqs:
        FAQ.objects.get_or_create(
            question=faq_data['question'],
            defaults=faq_data
        )
    print(f"Created {len(faqs)} FAQs")


def create_quotes():
    """Create quotes"""
    quotes = [
        {
            'text': 'How we educate the mind will change with the times; how we cultivate the heart is and will remain timeless.',
            'author': 'Blessed Basil Moreau',
            'author_title': 'Founder of the Congregation of Holy Cross',
            'order': 1,
        },
        {
            'text': 'People who suffer have something to offer to God. When they succeed in enduring their suffering, that is a daily miracle.',
            'author': 'Saint André Bessette',
            'author_title': 'Miracle Worker & Healer',
            'order': 2,
        },
        {
            'text': 'If families give Our Lady fifteen minutes a day by reciting the Rosary, I assure them that their homes will become, by God\'s grace, peaceful places.',
            'author': 'Venerable Patrick Peyton',
            'author_title': 'The Rosary Priest',
            'order': 3,
        },
        {
            'text': 'For those who live by faith, the cross is a treasure more valuable than gold and precious stones.',
            'author': 'Blessed Basil Moreau',
            'author_title': 'Founder of the Congregation of Holy Cross',
            'order': 4,
        },
    ]
    
    for quote_data in quotes:
        Quote.objects.get_or_create(
            text=quote_data['text'],
            defaults=quote_data
        )
    print(f"Created {len(quotes)} quotes")


def create_hero_slides():
    """Create hero slides"""
    slides = [
        {
            'title': 'Welcome to St. Joseph Province',
            'subtitle': 'A community of faith, service, and education',
            'button_text': 'Explore Our Mission',
            'button_link': '/about',
            'order': 1,
        },
        {
            'title': 'Educating Hearts and Minds',
            'subtitle': 'Following the vision of Blessed Basil Moreau',
            'button_text': 'Our Ministries',
            'button_link': '/ministries',
            'order': 2,
        },
        {
            'title': 'Serving the Poor and Marginalized',
            'subtitle': 'Making a difference in communities across Bangladesh',
            'button_text': 'Get Involved',
            'button_link': '/contact',
            'order': 3,
        },
    ]
    
    for slide_data in slides:
        HeroSlide.objects.get_or_create(
            title=slide_data['title'],
            defaults=slide_data
        )
    print(f"Created {len(slides)} hero slides")


def create_history_events():
    """Create history timeline events"""
    events = [
        {
            'year': 1853,
            'title': 'First Holy Cross Missionaries Arrive',
            'description': 'The first group of priests, brothers, and sisters arrived in Calcutta on May 20, 1853, and made their way to Dhaka and Noakhali by June.',
            'order': 1,
        },
        {
            'year': 1949,
            'title': 'Notre Dame College Founded',
            'description': 'Notre Dame College in Dhaka was founded, which would become the premier institution of higher secondary education in Bangladesh.',
            'order': 2,
        },
        {
            'year': 1954,
            'title': 'St. Joseph High School Established',
            'description': 'St. Joseph High School was established on March 19, 1954, at 16 Monir Hossain Lane, Narinda, Dhaka, with only four students.',
            'order': 3,
        },
        {
            'year': 1965,
            'title': 'School Moved to Mohammadpur',
            'description': 'St. Joseph School was formally shifted to its newly built campus at 97 Asad Avenue, Mohammadpur, Dhaka.',
            'order': 4,
        },
        {
            'year': 1998,
            'title': 'St. Joseph Province Established',
            'description': 'St. Joseph Province was officially established as a separate province for the Brothers of Holy Cross in Bangladesh.',
            'order': 5,
        },
        {
            'year': 2014,
            'title': 'Notre Dame University Bangladesh',
            'description': 'Notre Dame University Bangladesh held its first classes on December 7, 2014, fulfilling a long-held dream.',
            'order': 6,
        },
        {
            'year': 2016,
            'title': 'First Cardinal from Bangladesh',
            'description': 'Patrick D\'Rosario, C.S.C., Archbishop of Dhaka, was created a Cardinal by Pope Francis - the first Cardinal ever from Bangladesh.',
            'order': 7,
        },
        {
            'year': 2024,
            'title': 'Silver Jubilee Celebration',
            'description': 'St. Joseph Province celebrated its 25th Anniversary with two days of celebrations at the Provincial House in Mohammadpur.',
            'order': 8,
        },
    ]
    
    for event_data in events:
        HistoryEvent.objects.get_or_create(
            year=event_data['year'],
            title=event_data['title'],
            defaults=event_data
        )
    print(f"Created {len(events)} history events")


def main():
    print("Creating sample data for St. Joseph Province...")
    print("-" * 50)
    
    create_team_members()
    create_brothers()
    create_ministries()
    create_news()
    create_obituaries()
    create_faqs()
    create_quotes()
    create_hero_slides()
    create_history_events()
    
    print("-" * 50)
    print("Sample data created successfully!")


if __name__ == '__main__':
    main()
