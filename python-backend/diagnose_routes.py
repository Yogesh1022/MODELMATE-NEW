"""Diagnose route registration issues"""
import sys
sys.path.insert(0, '.')

print("=" * 60)
print("ROUTE DIAGNOSTICS")
print("=" * 60)

# Test auth_secure import
print("\n1. Testing auth_secure import...")
try:
    from api.auth_secure import router as auth_router
    print("   ✅ auth_secure imported successfully")
    print(f"   Routes in auth_router:")
    for route in auth_router.routes:
        if hasattr(route, 'path') and hasattr(route, 'methods'):
            print(f"      {list(route.methods)} {route.path}")
except Exception as e:
    print(f"   ❌ FAILED: {e}")
    import traceback
    traceback.print_exc()

# Test app import
print("\n2. Testing app import...")
try:
    from app import app
    print("   ✅ app imported successfully")
    
    print(f"\n3. All registered routes in FastAPI app:")
    auth_routes_found = []
    for route in app.routes:
        if hasattr(route, 'path'):
            methods = list(route.methods) if hasattr(route, 'methods') else ['N/A']
            path = route.path
            print(f"      {methods} {path}")
            
            if '/auth/' in path:
                auth_routes_found.append(path)
    
    print(f"\n4. Auth routes found: {len(auth_routes_found)}")
    if len(auth_routes_found) == 0:
        print("   ❌ NO AUTH ROUTES REGISTERED!")
        print("   This is why you're getting 404 errors.")
    else:
        print("   ✅ Auth routes are registered:")
        for path in auth_routes_found:
            print(f"      {path}")
            
except Exception as e:
    print(f"   ❌ FAILED: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
