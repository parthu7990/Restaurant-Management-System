import os, django, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gwalia_sweets.settings')
django.setup()

from apps.menu.models import MenuItem
from apps.users.models import CustomUser

MENU_ITEMS = [
    # MAIN COURSE
    {'name':'Paneer Butter Masala','category':'main_course','price':220,'description':'Creamy cottage cheese cubes simmered in rich tomato-butter gravy with aromatic spices','image_url':'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Dal Makhani','category':'main_course','price':180,'description':'Slow-cooked black lentils in velvety butter and cream sauce, a North Indian classic','image_url':'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Palak Paneer','category':'main_course','price':200,'description':'Fresh cottage cheese cubes in smooth, spiced spinach gravy','image_url':'https://images.unsplash.com/photo-1604152135912-04a022e23696?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Shahi Paneer','category':'main_course','price':240,'description':'Royal paneer curry with cashew paste, saffron and whole spices','image_url':'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Chole Bhature','category':'main_course','price':160,'description':'Spiced chickpea curry served with fluffy deep-fried bhature bread','image_url':'https://images.unsplash.com/photo-1517244683847-7456b63c5969?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Kadhi Pakora','category':'main_course','price':150,'description':'Crispy pakoras floating in tangy yogurt-based kadhi, topped with mustard tadka','image_url':'https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500&q=80','is_veg':True,'is_featured':False},
    # RICE
    {'name':'Veg Biryani','category':'rice','price':200,'description':'Fragrant basmati rice layered with mixed vegetables, saffron and whole spices','image_url':'https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Jeera Rice','category':'rice','price':120,'description':'Steamed basmati rice tempered with cumin seeds, ghee and fresh coriander','image_url':'https://images.unsplash.com/photo-1516714435131-44d6b64dc6a2?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Gujarati Khichdi','category':'rice','price':130,'description':'Comforting rice and lentil porridge, a Gujarat household staple with ghee','image_url':'https://images.unsplash.com/photo-1546549032-9571cd6b27df?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Peas Pulao','category':'rice','price':140,'description':'Aromatic basmati rice cooked with green peas, cardamom and bay leaves','image_url':'https://images.unsplash.com/photo-1596560548464-f010549b84d7?w=500&q=80','is_veg':True,'is_featured':False},
    # BREADS
    {'name':'Garlic Naan','category':'breads','price':60,'description':'Soft leavened bread topped with garlic butter and herbs, baked in tandoor','image_url':'https://images.unsplash.com/photo-1584717498695-2e4e0e2e9aa9?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Butter Roti','category':'breads','price':30,'description':'Whole wheat flatbread freshly made on tawa and finished with butter','image_url':'https://images.unsplash.com/photo-1589916327580-3b1e76be8d42?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Puri','category':'breads','price':40,'description':'Deep-fried golden puffed bread, perfect with sabzi or halwa','image_url':'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Stuffed Paratha','category':'breads','price':70,'description':'Whole wheat flatbread stuffed with spiced potato or paneer filling','image_url':'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=500&q=80','is_veg':True,'is_featured':False},
    # SNACKS
    {'name':'Samosa (2 pcs)','category':'snacks','price':40,'description':'Crispy pastry shells filled with spiced potato and peas, served with chutneys','image_url':'https://images.unsplash.com/photo-1601050690117-94f5f7a4e84c?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Pav Bhaji','category':'snacks','price':100,'description':'Spiced mashed vegetable curry served with buttered, toasted pav buns','image_url':'https://images.unsplash.com/photo-1606491048802-8342506d6471?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Dhokla','category':'snacks','price':80,'description':'Steamed fermented chickpea flour cake with mustard-curry leaf tadka','image_url':'https://images.unsplash.com/photo-1630383249896-424e482df921?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Kachori','category':'snacks','price':30,'description':'Crispy deep-fried pastry stuffed with spiced lentil or onion filling','image_url':'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Bhel Puri','category':'snacks','price':60,'description':'Mumbai-style tangy puffed rice chaat with chutneys, onions and sev','image_url':'https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=500&q=80','is_veg':True,'is_featured':False},
    # SWEETS
    {'name':'Gulab Jamun (4 pcs)','category':'sweets','price':80,'description':'Soft khoya dumplings soaked in rose-scented sugar syrup, served warm','image_url':'https://images.unsplash.com/photo-1666695656766-38ededaca5db?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Jalebi','category':'sweets','price':60,'description':'Crispy spiral sweets soaked in saffron sugar syrup, made fresh daily','image_url':'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Kaju Katli (250g)','category':'sweets','price':350,'description':'Diamond-shaped cashew fudge with silver vark, melt-in-mouth texture','image_url':'https://images.unsplash.com/photo-1481391319762-47dff72954d9?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Rasmalai (2 pcs)','category':'sweets','price':120,'description':'Soft cottage cheese patties in chilled saffron-cardamom cream sauce','image_url':'https://images.unsplash.com/photo-1666695656766-38ededaca5db?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Mohanthal (250g)','category':'sweets','price':280,'description':'Traditional Gujarati gram flour sweet with ghee, cardamom and nuts','image_url':'https://images.unsplash.com/photo-1481391319762-47dff72954d9?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Halwa (bowl)','category':'sweets','price':80,'description':'Rich semolina pudding with ghee, sugar, cardamom and dry fruits','image_url':'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=500&q=80','is_veg':True,'is_featured':False},
    # BEVERAGES
    {'name':'Mango Lassi','category':'beverages','price':90,'description':'Thick, creamy mango and yogurt blended drink, chilled to perfection','image_url':'https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=500&q=80','is_veg':True,'is_featured':True},
    {'name':'Masala Chai','category':'beverages','price':40,'description':'Aromatic spiced milk tea with ginger, cardamom and cinnamon','image_url':'https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Sweet Lassi','category':'beverages','price':70,'description':'Chilled sweet yogurt drink, blended smooth with sugar and rose water','image_url':'https://images.unsplash.com/photo-1568625365131-079e026a927d?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Thandai','category':'beverages','price':100,'description':'Traditional chilled milk drink with nuts, seeds, spices and rose petals','image_url':'https://images.unsplash.com/photo-1596560548464-f010549b84d7?w=500&q=80','is_veg':True,'is_featured':False},
    {'name':'Fresh Lime Soda','category':'beverages','price':60,'description':'Freshly squeezed lemon with chilled soda, salted or sweet as you like','image_url':'https://images.unsplash.com/photo-1553361371-9b22f78e8b1d?w=500&q=80','is_veg':True,'is_featured':False},
]

def run():
    # Clear existing
    MenuItem.objects.all().delete()
    
    for data in MENU_ITEMS:
        MenuItem.objects.create(**data, is_available=True)
    
    print(f"✅ Created {len(MENU_ITEMS)} menu items")
    
    # Create superuser if not exists
    if not CustomUser.objects.filter(username='admin').exists():
        CustomUser.objects.create_superuser(
            username='admin', password='admin123',
            email='admin@gwaliasweets.in', first_name='Admin',
            is_admin_user=True
        )
        print("✅ Created admin user: admin / admin123")
    else:
        print("ℹ️  Admin user already exists")

if __name__ == '__main__':
    run()
