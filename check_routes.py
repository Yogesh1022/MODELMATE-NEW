import sys
sys.path.insert(0, 'python-backend')

from app import app

print("Checking registered routes...")
print("=" * 60)

auth_routes = []
other_routes = []

for route in app.routes:
    if hasattr(route, 'path') and hasattr(route, 'methods'):
        route_info = f"{', '.join(route.methods):15} {route.path}"
        if '/auth/' in route.path:
            auth_routes.append(route_info)
        else:
            other_routes.append(route_info)

print("\nAUTH ROUTES:")
if auth_routes:
    for r in auth_routes:
        print(f"  {r}")
else:
    print("  ❌ NO AUTH ROUTES FOUND!")

print(f"\nOTHER ROUTES: {len(other_routes)} routes")
for r in other_routes[:10]:
    print(f"  {r}")

print("=" * 60)
