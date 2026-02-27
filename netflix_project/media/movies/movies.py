from streaming.models import Category, Movie

action = Category.objects.create(name='Action')
comedy = Category.objects.create(name='Comedy')

movie = Movie.objects.first()
movie.category = action
movie.save()
