import pygame
from barrier import Barrier 

def test_one_hit ():
    b = Barrier (40,65)
    b.hit ()
    assert b.health == 3

def test_last_hit ():
    a = Barrier (50,70)
    a.hit  ()
    a.hit  ()
    a.hit  ()
    a.hit  ()
    assert a.alive == False

def test_hit_after_destroyed():
    c = Barrier (80,120)
    c.hit ()
    c.hit ()
    c.hit ()
    c.hit ()
    c.hit ()
    assert c.health == 0
    assert c.rect.height == 0

def test_hit_makes_barrier_shorter():
    d = Barrier(40, 60)
    d.hit()
    assert d.rect.height == 30

def test_other_barrier_untouched():
    e = Barrier(25, 80)
    f = Barrier(55, 30)
    f.hit()
    assert e.health == 4
    assert e.rect.height == 40


def test_bullets_from_top():
    g = Barrier (100,300)
    bullet = pygame.Rect (120,295,4,10)
    assert g.connected(bullet) ==True
    assert g.health == 4
    assert g.rect.height == 40

def test_bullets_from_bottom():
    r = Barrier (100,300)
    bullet = pygame.Rect (120,335,4,10)
    assert r.hit_by (bullet) ==True
    assert r.health ==3
    assert r.rect.height == 30

def test_bullets_from_far_away():
    g3 = Barrier (100,300)
    bullet = pygame.Rect (300,100,4,10)
    assert g3.connected(bullet) ==False
    assert g3.health ==4
    assert g3.rect.height == 40

def test_bullets_destroyed():
    g4 = Barrier (100,300)
    g4.hit  ()
    g4.hit  ()
    g4.hit  ()
    g4.hit  ()
    bullet = pygame.Rect (120,335,4,10)
    assert g4.connected(bullet) == False

def test_bullets_from_top_shrinks():
    r = Barrier (100,300)
    bullet = pygame.Rect (120,295,4,10)
    assert r.hit_by (bullet) ==True
    assert r.health ==3
    assert r.rect.height == 30     
