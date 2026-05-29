from django.shortcuts import render, get_object_or_404, redirect
from . models import Band, Listing
from . forms import ContactForm, BandForm
from django.core.mail import send_mail




def home_page(request):

    bands = Band.objects.all()

    return render(request, 'listings/index.html', context={'bands': bands})


def liste_listings(request):
    listings = Listing.objects.all()

    return render(request, 'listings/listing.html', context={'listings':listings})


# ajout de band coté utilisateur via l'interface

def band_create(request):
    if request.method == "POST":

        form = BandForm(request.POST)
        
        if form.is_valid():
           band = form.save()
           return redirect('detail', band.id)
        print(form.errors)
    else:
        form = BandForm()
        

    return render(request, 'listings/band_create.html', context={'form': form})


#modifier

def band_update(request, id):
    band = get_object_or_404(Band, id=id)
    if request.method == "POST":
        form = BandForm(request.POST, instance=band)
        if form.is_valid():
            form.save()
            return redirect ('detail', band.id)
    else:
        form = BandForm(instance=band)

    return render(request, 'listings/band_update.html', context={'form':form})



#supprimer

def band_delete(request, id):
    band = Band.objects.get( id=id)

    if request.method == "POST":
        band.delete()
        return redirect('home')
    
    return render(request,'listings/band_delete.html', context= {"band":band})


#page detail
def detail_band(request, id):
    band= get_object_or_404(Band, id =id)


    return render(request, 'listings/detail_band.html', context={'band':band})




# envoi de mail via un formulaire de contact
def contacter(request):

    if request.method == "POST":

        form = ContactForm()
        if form.is_valid():
            send_mail(
                subject=f"Message de {form.cleaned_data["name"] or "anonyme"} via le formulaire de contact",
                message= form.cleaned_data["message"],
                from_email= form.cleaned_data["email"],
                recipient_list= ["admin"],
            )
        return redirect ("contact")
    else:
        form = ContactForm()

    return render(request, 'listings/contact.html', context={'form':form})