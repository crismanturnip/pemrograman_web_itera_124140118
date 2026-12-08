def test_category_crud(testapp):
    created = testapp.post_json('/api/v1/categories', {'name': 'Elektronik'})
    assert created.status_code == 201
    category_id = created.json['id']

    assert testapp.get('/api/v1/categories').json[0]['id'] == category_id
    assert testapp.get(f'/api/v1/categories/{category_id}').json['name'] == 'Elektronik'

    updated = testapp.put_json(
        f'/api/v1/categories/{category_id}', {'name': 'Perangkat Elektronik'}
    )
    assert updated.json['name'] == 'Perangkat Elektronik'

    assert testapp.delete(f'/api/v1/categories/{category_id}').status_code == 204
    assert testapp.get(f'/api/v1/categories/{category_id}', status=404).status_code == 404


def test_product_crud_and_validation(testapp):
    category = testapp.post_json('/api/v1/categories', {'name': 'Peralatan'})
    category_id = category.json['id']
    payload = {
        'name': 'Test Product',
        'price': 10.99,
        'sku': 'TEST123',
        'category_id': category_id,
    }

    created = testapp.post_json('/api/v1/products', payload)
    assert created.status_code == 201
    product_id = created.json['id']
    assert created.json['category_id'] == category_id

    assert testapp.get('/api/v1/products').json[0]['id'] == product_id
    assert testapp.get(f'/api/v1/products/{product_id}').json['sku'] == 'TEST123'
    assert testapp.post_json('/api/v1/products', payload, status=400).status_code == 400
    assert testapp.post_json(
        '/api/v1/products', {**payload, 'sku': 'TEST124', 'price': -1}, status=400
    ).status_code == 400

    updated = testapp.put_json(
        f'/api/v1/products/{product_id}', {'price': 12.99}
    )
    assert updated.json['price'] == 12.99

    assert testapp.delete(f'/api/v1/products/{product_id}').status_code == 204
    assert testapp.get(f'/api/v1/products/{product_id}', status=404).status_code == 404
    assert testapp.delete(f'/api/v1/categories/{category_id}').status_code == 204
