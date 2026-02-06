import os
import django
from datetime import date

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stjoseph.settings')
django.setup()

from api.models import HolyPerson

def populate():
    # Clear existing data
    print("Clearing existing Holy Persons...")
    HolyPerson.objects.all().delete()

    data = [
        {
            "name": "Saint André Bessette",
            "title": "saint",
            "birth_date": date(1845, 8, 9),
            "birth_place": "Saint-Grégoire-d'Iberville, Quebec, Canada",
            "death_date": date(1937, 1, 6),
            "death_place": "Montreal, Quebec, Canada",
            "feast_day": "January 7",
            "beatification_date": date(1982, 5, 23),
            "canonization_date": date(2010, 10, 17),
            "patronage": "Family caregivers, Canada",
            "quote": "It is with the smallest brushes that the Artist paints the best pictures.",
            "short_description": "First saint of the Congregation of Holy Cross, known as the 'Miracle Man of Montreal'.",
            "biography": """<p>Saint André Bessette, born Alfred Bessette, was a lay brother of the Congregation of Holy Cross and a significant figure of the Roman Catholic Church in Quebec, Canada. He is known as the "Miracle Man of Montreal".</p>

<p>Orphaned at 12, he worked various jobs before joining the Congregation of Holy Cross in 1870. Due to his poor health and lack of education, he was initially assigned as the porter of Notre Dame College in Montreal, a post he held for 40 years. He often joked, "At the end of my novitiate, my superiors showed me the door, and I stayed there for 40 years."</p>

<p>Brother André was deeply devoted to Saint Joseph. He welcomed the sick and broken-hearted at the college door, praying with them and recommending devotion to St. Joseph. Many people reported being cured of their ailments after his prayers. As his reputation spread, thousands came to see him.</p>

<p>He founded Saint Joseph's Oratory of Mount Royal, which is now the largest shrine dedicated to Saint Joseph in the world. He died in 1936 at the age of 91. Over a million people attended his wake.</p>

<p>He was canonized by Pope Benedict XVI on October 17, 2010.</p>"""
        },
        {
            "name": "Blessed Basil Moreau",
            "title": "blessed",
            "birth_date": date(1799, 2, 11),
            "birth_place": "Laigné-en-Belin, France",
            "death_date": date(1873, 1, 20),
            "death_place": "Le Mans, France",
            "feast_day": "January 20",
            "beatification_date": date(2007, 9, 15),
            "patronage": "Congregation of Holy Cross",
            "quote": "With eyes of faith consider the greatness of your mission and the wonderful amount of good which you can accomplish.",
            "short_description": "Founder of the Congregation of Holy Cross.",
            "biography": """<p>Blessed Basil Anthony-Marie Moreau was a French priest and the founder of the Congregation of Holy Cross. Born during the turmoil of the French Revolution, he grew up in a time when the Church was being persecuted.</p>

<p>Ordained a priest in 1821, he recognized the need for revitalization in education and pastoral care. In 1837, he united his auxiliary priests with the Brothers of St. Joseph (founded by Fr. Jacques Dujarié) to form the Congregation of Holy Cross. He later added a society of sisters, the Marianites of Holy Cross.</p>

<p>Moreau's vision was an apostolic community modeled on the Holy Family, with priests, brothers, and sisters working together. He sent missionaries around the world, including to the United States (University of Notre Dame), Canada, and East Bengal (now Bangladesh).</p>

<p>He faced many trials and misunderstandings within his community but remained steadfast in his trust in Divine Providence. He was beatified in Le Mans, France, on September 15, 2007.</p>"""
        },
        {
            "name": "Venerable Patrick Peyton",
            "title": "venerable",
            "birth_date": date(1909, 1, 9),
            "birth_place": "Carracastle, County Mayo, Ireland",
            "death_date": date(1992, 6, 3),
            "death_place": "Los Angeles, California, USA",
            "short_description": "The 'Rosary Priest' who coined the phrase 'The family that prays together stays together'.",
            "quote": "The family that prays together stays together.",
            "biography": """<p>Venerable Patrick Peyton, C.S.C., known worldwide as "The Rosary Priest," was an Irish-American priest of the Congregation of Holy Cross. He is famous for leading a massive crusade for family prayer and for coining the famous phrase, "The family that prays together stays together."</p>

<p>Born in Ireland, he immigrated to the United States and worked as a sexton not far from the University of Notre Dame. He entered the seminary but was stricken with tuberculosis. He attributed his miraculous recovery to the intercession of the Blessed Virgin Mary and promised to dedicate his life to Mary and the Rosary.</p>

<p>Father Peyton founded the Family Rosary Crusade. He utilized radio, television, and film to spread his message, producing programs with Hollywood stars. He held massive Rosary rallies around the world, drawing millions of people.</p>

<p>Pope Francis declared him Venerable on December 18, 2017.</p>"""
        },
        {
            "name": "Servant of God Theotonius Ganguly",
            "title": "servant",
            "birth_date": date(1920, 2, 18),
            "birth_place": "Hashnabad, Dhaka, Bangladesh",
            "death_date": date(1977, 9, 2),
            "death_place": "Dhaka, Bangladesh",
            "short_description": "First Bengali Archbishop of Dhaka and a dedicated educator.",
            "quote": "Love is the only force that can change the world.",
            "biography": """<p>Servant of God Theotonius Amal Ganguly, C.S.C., was the second Archbishop of Dhaka and the first Bengali to hold that position. He is a beloved figure in the Catholic Church of Bangladesh.</p>

<p>Educated by the Holy Cross Brothers, he joined the Congregation and was ordained a priest in 1946. He received his doctorate from the University of Notre Dame. He served as a professor and principal at Notre Dame College in Dhaka.</p>

<p>He was known for his humility, gentleness, and deep spirituality. During the Liberation War of Bangladesh in 1971, he played a crucial role in protecting people and advocating for peace. He lived a simple life, often giving away his own belongings to the poor.</p>

<p>His cause for canonization was opened in 2006.</p>"""
        },
        {
            "name": "Servant of God Flavian Laplante",
            "title": "servant",
            "birth_date": date(1907, 7, 27),
            "birth_place": "Saint-Louis-de-Richelieu, Quebec, Canada",
            "death_date": date(1981, 6, 19),
            "death_place": "Diang, Chittagong, Bangladesh",
            "short_description": "Dedicated missionary to the fishermen of Chittagong.",
            "quote": "To serve the poor is to serve Christ.",
            "biography": """<p>Servant of God Flavian Laplante, C.S.C., was a Canadian Holy Cross Brother who spent nearly 50 years as a missionary in Bangladesh (formerly East Pakistan).</p>

<p>He arrived in Chittagong in 1932. He is best known for his work with the fishermen communities in the coastal areas. After World War II and the famine, he organized the fishermen into cooperatives, helped them acquire boats and nets, and fought for their rights against exploitation.</p>

<p>Brother Flavian established the "Miriam Ashram" in Diang, near Chittagong, where he set up an orphanage and a school. In his later years, he lived as a hermit (Sadhu) at the ashram, dedicating himself to prayer and service to the poor.</p>

<p>He is remembered as a champion of the marginalized and a saintly figure among the people of Chittagong.</p>"""
        }
    ]

    for p_data in data:
        person, created = HolyPerson.objects.get_or_create(
            name=p_data['name'],
            defaults=p_data
        )
        if created:
            print(f"Created: {person.name}")
        else:
            print(f"Updated: {person.name}")
            for key, value in p_data.items():
                setattr(person, key, value)
            person.save()

if __name__ == '__main__':
    populate()
