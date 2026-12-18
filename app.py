import pandas as pd
from flask import Flask, render_template, request, abort
from flask_paginate import Pagination

app = Flask(__name__)
df = pd.read_csv("all_providers.csv", dtype={"CMS Certification Number (CCN)": str})

@app.route("/")
def hello_world():
    return "<p>TO find a list of nursing homes, please use the link + /nursinghomes</p>"

@app.route("/nursinghomes")
def nursinghomes():
    # Convert the CSV to a list of dicts
    nursing_homes = df.to_dict('records')

    # Let's only send 20 for now
    PER_PAGE = 20
    current_page = int(request.args.get('page', 1))
    start = PER_PAGE * current_page - PER_PAGE
    end = PER_PAGE * current_page

    nursing_homes = nursing_homes[start:end]

    pagination = Pagination(total=df.shape[0],
                            page=current_page,
                            per_page=PER_PAGE)


    # Send the dicts to the page
    return render_template(
        'nursinghomes.html',
        nursing_homes=nursing_homes,
        pagination=pagination
    )

@app.route("/nursinghomes/<home_id>")
def nursinghome(home_id):
    matching_rows = df[df['CMS Certification Number (CCN)'] == home_id]

    if matching_rows.empty:
        abort(404)

    nursing_home = matching_rows.to_dict('records')[0]

    return render_template(
        'nursinghome.html',
        home=nursing_home
    )
@app.route("/states/<string:state_name>")
def by_state(state_name):
    # Open the CSV and filter
    matching_rows = df[df['State_x'] == state_name]

    # Convert to a list of dicts
    nursing_homes = matching_rows.to_dict('records')

    # Send all of the nursing homes to a new template
    # also send the state name!
    return render_template(
        'state.html',
        state_name=state_name,
        nursing_homes=nursing_homes
    )