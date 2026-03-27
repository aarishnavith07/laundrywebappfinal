from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/how-it-works')
def how_it_works():
    return render_template('pages/how_it_works.html', title='How it Works')

@main_bp.route('/services')
def services():
    return render_template('pages/services.html', title='Services')

@main_bp.route('/about-us')
def about_us():
    return render_template('pages/about.html', title='About Us')

@main_bp.route('/contact')
def contact():
    return render_template('pages/contact.html', title='Contact Us')
